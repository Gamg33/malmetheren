package io.github.gamg33.livingworld.siege.server;

import com.mojang.brigadier.CommandDispatcher;
import com.mojang.brigadier.arguments.IntegerArgumentType;
import com.mojang.brigadier.arguments.LongArgumentType;
import com.mojang.brigadier.arguments.StringArgumentType;
import com.mojang.brigadier.context.CommandContext;
import io.github.gamg33.livingworld.LivingWorld;
import io.github.gamg33.livingworld.siege.DifficultyCalculator;
import io.github.gamg33.livingworld.siege.DifficultySnapshot;
import io.github.gamg33.livingworld.siege.SiegeDirector;
import io.github.gamg33.livingworld.siege.SiegeEffect;
import io.github.gamg33.livingworld.siege.SiegeMachine;
import io.github.gamg33.livingworld.siege.SiegeRecord;
import io.github.gamg33.livingworld.siege.WavePlanner;
import io.github.gamg33.livingworld.siege.data.SiegeDefinitions;
import io.github.gamg33.livingworld.siege.data.SiegeTemplate;
import net.minecraft.commands.CommandSourceStack;
import net.minecraft.commands.Commands;
import net.minecraft.commands.arguments.UuidArgument;
import net.minecraft.network.chat.Component;

import java.time.Instant;
import java.util.ArrayList;
import java.util.List;
import java.util.Map;
import java.util.TreeMap;
import java.util.UUID;

/**
 * {@code /livingworld siege ...} admin commands: rules, plan (dry run), status, inspect, abort, due.
 * Read-only commands need permission 2; state-changing ones need 3 and are written to the log for audit.
 */
public final class SiegeCommands {
    static final int READ = 2;
    static final int WRITE = 3;

    private SiegeCommands() {
    }

    public static void register(CommandDispatcher<CommandSourceStack> dispatcher) {
        dispatcher.register(Commands.literal(LivingWorld.MOD_ID).then(Commands.literal("siege")
                .requires(s -> s.hasPermission(READ))
                .then(Commands.literal("rules").executes(SiegeCommands::rules))
                .then(Commands.literal("plan")
                        .then(Commands.argument("template", StringArgumentType.word())
                                .then(Commands.argument("tier", IntegerArgumentType.integer(1, 5))
                                        .then(Commands.argument("victories", IntegerArgumentType.integer(0, 1000))
                                                .then(Commands.argument("defenders", IntegerArgumentType.integer(1, 64))
                                                        .executes(c -> plan(c, 0L))
                                                        .then(Commands.argument("seed", LongArgumentType.longArg())
                                                                .executes(c -> plan(c, LongArgumentType.getLong(c, "seed")))))))))
                .then(Commands.literal("status").executes(SiegeCommands::status))
                .then(Commands.literal("inspect")
                        .then(Commands.argument("settlement", UuidArgument.uuid()).executes(SiegeCommands::inspect)))
                .then(Commands.literal("abort").requires(s -> s.hasPermission(WRITE))
                        .then(Commands.argument("settlement", UuidArgument.uuid()).executes(SiegeCommands::abort)))
                .then(Commands.literal("due").requires(s -> s.hasPermission(WRITE))
                        .then(Commands.argument("settlement", UuidArgument.uuid()).executes(SiegeCommands::due)))));
    }

    private static void say(CommandContext<CommandSourceStack> c, String line) {
        c.getSource().sendSuccess(() -> Component.literal(line), false);
    }

    private static int fail(CommandContext<CommandSourceStack> c, String line) {
        c.getSource().sendFailure(Component.literal(line));
        return 0;
    }

    private static int rules(CommandContext<CommandSourceStack> c) {
        SiegeDefinitions d = SiegeService.definitions();
        if (SiegeService.definitionsError() != null) {
            say(c, "Siege data error: " + SiegeService.definitionsError());
        }
        if (d == null) {
            return fail(c, "No valid siege definitions loaded.");
        }
        var r = d.rules();
        say(c, "Templates: " + new TreeMap<>(d.templates()).keySet() + " (default " + r.defaultTemplate() + ")");
        say(c, "Enemies: " + d.enemies().size() + ", max active " + r.maxActiveUnits() + ", max concurrent sieges "
                + r.maxConcurrentSieges());
        say(c, "First siege >= " + r.minPreparationHours() + "h after covenant, then every " + r.intervalHours()
                + "h; needs " + r.minOnlineDefenders() + " online, " + (int) (r.readyFraction() * 100) + "% ready");
        return 1;
    }

    private static int plan(CommandContext<CommandSourceStack> c, long seed) {
        SiegeDefinitions d = SiegeService.definitions();
        if (d == null) {
            return fail(c, "No valid siege definitions loaded.");
        }
        String tid = StringArgumentType.getString(c, "template");
        SiegeTemplate t = d.template(tid).orElse(null);
        if (t == null) {
            return fail(c, "Unknown template " + tid);
        }
        DifficultySnapshot snap = DifficultyCalculator.snapshot(d.rules(), IntegerArgumentType.getInteger(c, "tier"),
                IntegerArgumentType.getInteger(c, "victories"), IntegerArgumentType.getInteger(c, "defenders"));
        say(c, "Dry run " + tid + ": budget " + snap.budget() + " (+" + snap.perWave() + "/wave), seed " + seed);
        var plan = WavePlanner.plan(d, t, snap, seed);
        for (int i = 0; i < plan.size(); i++) {
            Map<String, Integer> counts = new TreeMap<>();
            plan.get(i).forEach(id -> counts.merge(id, 1, Integer::sum));
            say(c, "  wave " + (i + 1) + " '" + t.waves().get(i).id() + "': " + plan.get(i).size() + " units, cost "
                    + WavePlanner.cost(d, plan.get(i)) + " " + counts);
        }
        return 1;
    }

    private static SiegeDirector director(CommandContext<CommandSourceStack> c) {
        SiegeSavedData data = SiegeSavedData.get(c.getSource().getServer());
        if (data.director() == null) {
            fail(c, "Sieges disabled: saved state unreadable (" + data.loadError() + ")");
        }
        return data.director();
    }

    private static int status(CommandContext<CommandSourceStack> c) {
        SiegeDirector d = director(c);
        if (d == null) {
            return 0;
        }
        say(c, d.records().size() + " siege record(s), " + d.runningEvents() + " running, ledger "
                + d.ledger().size());
        for (SiegeRecord r : d.records()) {
            say(c, "  " + r.settlementId() + " " + r.state() + " due " + time(r.nextDueAtMs()) + " W/L "
                    + r.victories() + "/" + r.defeats());
        }
        return 1;
    }

    private static int inspect(CommandContext<CommandSourceStack> c) {
        SiegeDirector d = director(c);
        if (d == null) {
            return 0;
        }
        UUID id = UuidArgument.getUuid(c, "settlement");
        SiegeRecord r = d.get(id).orElse(null);
        if (r == null) {
            return fail(c, "No siege record for " + id);
        }
        say(c, id + ": " + r.state() + ", template " + r.templateId() + ", next due " + time(r.nextDueAtMs())
                + ", ward down until " + time(r.wardDisabledUntilMs()) + ", ready " + r.readyVotes().size());
        var ev = r.event();
        if (ev != null) {
            say(c, "  event " + ev.eventId() + " wave " + (ev.waveIndex() + 1) + "/" + ev.waveCount() + " core "
                    + ev.coreHp() + "/" + ev.template().coreHp() + " alive " + ev.aliveCount() + " to spawn "
                    + ev.remainingToSpawn() + " budget " + ev.difficulty().budget());
        }
        r.history().forEach(h -> say(c, "  history " + time(h.endedAtMs()) + " " + h.outcome() + " ("
                + h.reason() + "), waves " + h.wavesCleared()));
        return 1;
    }

    private static int abort(CommandContext<CommandSourceStack> c) {
        return mutate(c, "abort", (r, d, out, now) -> SiegeMachine.adminAbort(r, d.ledger(), now,
                "admin:" + c.getSource().getTextName(), out));
    }

    private static int due(CommandContext<CommandSourceStack> c) {
        return mutate(c, "due", (r, d, out, now) -> SiegeMachine.adminMakeDue(r, now, out));
    }

    private interface Action {
        SiegeMachine.Result run(SiegeRecord r, SiegeDirector d, List<SiegeEffect> out, long now);
    }

    private static int mutate(CommandContext<CommandSourceStack> c, String name, Action action) {
        SiegeSavedData data = SiegeSavedData.get(c.getSource().getServer());
        SiegeDirector d = director(c);
        if (d == null) {
            return 0;
        }
        UUID id = UuidArgument.getUuid(c, "settlement");
        SiegeRecord r = d.get(id).orElse(null);
        if (r == null) {
            return fail(c, "No siege record for " + id);
        }
        List<SiegeEffect> out = new ArrayList<>();
        SiegeMachine.Result res = action.run(r, d, out, System.currentTimeMillis());
        LivingWorld.LOGGER.info("[siege][audit] {} by {} on {} -> {}", name, c.getSource().getTextName(), id,
                res.key());
        out.forEach(SiegeService::logEffect);
        if (!res.ok()) {
            return fail(c, "Refused: " + res.key());
        }
        data.setDirty();
        say(c, "OK: " + res.key() + ", now " + r.state());
        return 1;
    }

    private static String time(long ms) {
        return ms <= 0 ? "-" : Instant.ofEpochMilli(ms).toString();
    }
}
