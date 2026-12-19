package io.github.gamg33.livingworld.siege;

import com.google.gson.JsonArray;
import com.google.gson.JsonElement;
import com.google.gson.JsonObject;
import io.github.gamg33.livingworld.siege.data.EnemyDef;
import io.github.gamg33.livingworld.siege.data.SiegeDataParser;
import io.github.gamg33.livingworld.siege.data.SiegeRules;
import io.github.gamg33.livingworld.siege.data.SiegeTemplate;
import io.github.gamg33.livingworld.siege.data.TargetKind;
import io.github.gamg33.livingworld.siege.data.WaveDef;

import java.util.ArrayList;
import java.util.List;
import java.util.Locale;
import java.util.Map;
import java.util.UUID;

/**
 * Versioned JSON form of the whole {@link SiegeDirector} state. Frozen definitions inside a running event are
 * written in the same shape as the data files and read back through {@link SiegeDataParser}, so a record can never
 * hold definitions the validator would reject.
 */
public final class SiegeCodec {
    private SiegeCodec() {
    }

    // ------------------------------------------------------------------ write

    public static JsonObject write(SiegeDirector d) {
        JsonObject root = new JsonObject();
        root.addProperty("schema_version", SiegeRecord.SCHEMA_VERSION);
        JsonArray recs = new JsonArray();
        d.records.values().forEach(r -> recs.add(writeRecord(r)));
        root.add("records", recs);
        JsonArray led = new JsonArray();
        for (RewardLedger.Entry e : d.ledger.all()) {
            JsonObject o = new JsonObject();
            o.addProperty("event", e.eventId.toString());
            o.addProperty("stage", e.stage);
            o.addProperty("recipient", e.recipient.toString());
            o.addProperty("town", e.town);
            o.addProperty("reward", e.rewardId);
            o.addProperty("status", e.status.name());
            o.addProperty("created", e.createdAtMs);
            o.addProperty("claimed", e.claimedAtMs);
            led.add(o);
        }
        root.add("ledger", led);
        return root;
    }

    private static JsonObject writeRecord(SiegeRecord r) {
        JsonObject o = new JsonObject();
        o.addProperty("settlement", r.settlementId.toString());
        o.addProperty("state", r.state.name());
        o.addProperty("template", r.templateId);
        o.addProperty("armed_at", r.armedAtMs);
        o.addProperty("next_due_at", r.nextDueAtMs);
        o.addProperty("ward_disabled_until", r.wardDisabledUntilMs);
        o.addProperty("victories", r.victories);
        o.addProperty("defeats", r.defeats);
        o.add("ready", uuids(r.readyVotes));
        JsonArray hist = new JsonArray();
        for (SiegeRecord.HistoryEntry h : r.history) {
            JsonObject ho = new JsonObject();
            ho.addProperty("event", h.eventId().toString());
            ho.addProperty("template", h.templateId());
            ho.addProperty("outcome", h.outcome().name());
            ho.addProperty("waves_cleared", h.wavesCleared());
            ho.addProperty("ended_at", h.endedAtMs());
            ho.addProperty("reason", h.reason());
            hist.add(ho);
        }
        o.add("history", hist);
        if (r.event != null) {
            o.add("event", writeEvent(r.event));
        }
        return o;
    }

    private static JsonObject writeEvent(SiegeRecord.ActiveEvent ev) {
        JsonObject o = new JsonObject();
        o.addProperty("id", ev.eventId.toString());
        o.add("rules", rulesJson(ev.rules));
        o.add("template", templateJson(ev.template));
        o.add("enemies", enemiesJson(ev.enemies));
        DifficultySnapshot d = ev.difficulty;
        JsonObject dj = new JsonObject();
        dj.addProperty("tier", d.tier());
        dj.addProperty("victories", d.victories());
        dj.addProperty("defenders", d.defenders());
        dj.addProperty("budget", d.budget());
        dj.addProperty("per_wave", d.perWave());
        o.add("difficulty", dj);
        JsonArray plan = new JsonArray();
        for (List<String> w : ev.plan) {
            JsonArray wa = new JsonArray();
            w.forEach(wa::add);
            plan.add(wa);
        }
        o.add("plan", plan);
        o.addProperty("launched_at", ev.launchedAtMs);
        o.addProperty("wave_index", ev.waveIndex);
        o.addProperty("state_ticks", ev.stateTicks);
        o.addProperty("event_ticks", ev.eventTicks);
        o.addProperty("spawn_cursor", ev.spawnCursor);
        o.addProperty("spawn_failures", ev.spawnFailures);
        o.addProperty("absent_ticks", ev.absentTicks);
        o.addProperty("core_hp", ev.coreHp);
        o.addProperty("waves_cleared", ev.wavesCleared);
        o.addProperty("next_slot", ev.nextSlot);
        o.addProperty("requeues", ev.requeues);
        if (ev.outcome != null) {
            o.addProperty("outcome", ev.outcome.name());
        }
        o.addProperty("outcome_reason", ev.outcomeReason);
        JsonArray alive = new JsonArray();
        ev.alive.forEach((id, u) -> {
            JsonObject a = new JsonObject();
            a.addProperty("entity", id.toString());
            a.addProperty("enemy", u.enemyId);
            alive.add(a);
        });
        o.add("alive", alive);
        JsonArray rq = new JsonArray();
        ev.requeue.forEach(rq::add);
        ev.inFlight.values().forEach(rq::add); // unconfirmed spawns are retried after load
        o.add("requeue", rq);
        JsonArray nodes = new JsonArray();
        ev.nodes.values().forEach(n -> {
            JsonObject no = new JsonObject();
            no.addProperty("id", n.id);
            no.addProperty("kind", n.kind.name());
            no.addProperty("max_hp", n.maxHp);
            no.addProperty("hp", n.hp);
            nodes.add(no);
        });
        o.add("nodes", nodes);
        o.add("participants", uuids(ev.participants));
        o.add("wave_participants", uuids(ev.waveParticipants));
        return o;
    }

    static JsonObject rulesJson(SiegeRules r) {
        JsonObject o = new JsonObject();
        o.addProperty("schema_version", SiegeDataParser.SCHEMA_VERSION);
        o.addProperty("default_template", r.defaultTemplate());
        o.addProperty("min_preparation_hours", r.minPreparationHours());
        o.addProperty("interval_hours", r.intervalHours());
        o.addProperty("abort_retry_hours", r.abortRetryHours());
        o.addProperty("min_online_defenders", r.minOnlineDefenders());
        o.addProperty("ready_fraction", r.readyFraction());
        o.addProperty("max_concurrent_sieges", r.maxConcurrentSieges());
        o.addProperty("preparation_ticks", r.preparationTicks());
        o.addProperty("intermission_ticks", r.intermissionTicks());
        o.addProperty("abandon_grace_ticks", r.abandonGraceTicks());
        o.addProperty("max_active_units", r.maxActiveUnits());
        o.addProperty("max_units_per_wave", r.maxUnitsPerWave());
        o.addProperty("max_spawn_failures", r.maxSpawnFailures());
        o.addProperty("base_budget", r.baseBudget());
        o.addProperty("per_tier_above_two", r.perTierAboveTwo());
        o.addProperty("per_victory", r.perVictory());
        o.addProperty("victory_bonus_cap", r.victoryBonusCap());
        o.addProperty("per_extra_defender", r.perExtraDefender());
        o.addProperty("per_wave_after_first", r.perWaveAfterFirst());
        o.addProperty("ward_disabled_hours", r.wardDisabledHours());
        return o;
    }

    static JsonObject templateJson(SiegeTemplate t) {
        JsonObject o = new JsonObject();
        o.addProperty("schema_version", SiegeDataParser.SCHEMA_VERSION);
        o.addProperty("id", t.id());
        o.addProperty("core_hp", t.coreHp());
        JsonArray waves = new JsonArray();
        for (WaveDef w : t.waves()) {
            JsonObject wo = new JsonObject();
            wo.addProperty("id", w.id());
            wo.addProperty("budget_bonus", w.budgetBonus());
            wo.addProperty("timeout_ticks", w.timeoutTicks());
            JsonArray req = new JsonArray();
            w.required().forEach(r -> {
                JsonObject ro = new JsonObject();
                ro.addProperty("enemy", r.enemy());
                ro.addProperty("count", r.count());
                req.add(ro);
            });
            wo.add("required", req);
            JsonArray pool = new JsonArray();
            w.pool().forEach(p -> {
                JsonObject po = new JsonObject();
                po.addProperty("enemy", p.enemy());
                po.addProperty("weight", p.weight());
                pool.add(po);
            });
            wo.add("pool", pool);
            waves.add(wo);
        }
        o.add("waves", waves);
        JsonObject rw = new JsonObject();
        rw.addProperty("wave_clear", t.rewards().waveClear());
        rw.addProperty("victory", t.rewards().victory());
        rw.addProperty("defeat", t.rewards().defeat());
        rw.addProperty("town_victory", t.rewards().townVictory());
        o.add("rewards", rw);
        return o;
    }

    static JsonObject enemiesJson(Map<String, EnemyDef> enemies) {
        JsonObject o = new JsonObject();
        o.addProperty("schema_version", SiegeDataParser.SCHEMA_VERSION);
        JsonArray arr = new JsonArray();
        enemies.values().stream().sorted(java.util.Comparator.comparing(EnemyDef::id)).forEach(e -> {
            JsonObject eo = new JsonObject();
            eo.addProperty("id", e.id());
            eo.addProperty("role", e.role().name().toLowerCase(Locale.ROOT));
            eo.addProperty("cost", e.cost());
            eo.addProperty("entity", e.entity());
            eo.addProperty("flying", e.flying());
            JsonArray t = new JsonArray();
            e.targets().stream().sorted().map(TargetKind::name).forEach(t::add);
            eo.add("targets", t);
            eo.addProperty("objective_damage", e.objectiveDamage());
            eo.addProperty("attack_cooldown_ticks", e.attackCooldownTicks());
            arr.add(eo);
        });
        o.add("enemies", arr);
        return o;
    }

    // ------------------------------------------------------------------ read

    /** Reads saved state, running {@link SiegeMigrations} first. Throws on anything it cannot trust. */
    public static SiegeDirector read(JsonObject rootIn) {
        JsonObject root = SiegeMigrations.migrate(rootIn);
        SiegeDirector d = new SiegeDirector();
        for (JsonElement el : root.getAsJsonArray("records")) {
            SiegeRecord r = readRecord(el.getAsJsonObject());
            if (d.records.put(r.settlementId, r) != null) {
                throw new IllegalStateException("duplicate siege record for settlement " + r.settlementId);
            }
        }
        for (JsonElement el : root.getAsJsonArray("ledger")) {
            JsonObject o = el.getAsJsonObject();
            UUID ev = UUID.fromString(o.get("event").getAsString());
            String stage = o.get("stage").getAsString();
            UUID rec = UUID.fromString(o.get("recipient").getAsString());
            d.ledger.restore(new RewardLedger.Entry(RewardLedger.key(ev, stage, rec), ev, stage, rec,
                    o.get("town").getAsBoolean(), o.get("reward").getAsString(), o.get("created").getAsLong(),
                    RewardLedger.Status.valueOf(o.get("status").getAsString()), o.get("claimed").getAsLong()));
        }
        return d;
    }

    private static SiegeRecord readRecord(JsonObject o) {
        SiegeRecord r = new SiegeRecord(UUID.fromString(o.get("settlement").getAsString()));
        r.state = SiegeState.valueOf(o.get("state").getAsString());
        r.templateId = o.get("template").getAsString();
        r.armedAtMs = o.get("armed_at").getAsLong();
        r.nextDueAtMs = o.get("next_due_at").getAsLong();
        r.wardDisabledUntilMs = o.get("ward_disabled_until").getAsLong();
        r.victories = o.get("victories").getAsInt();
        r.defeats = o.get("defeats").getAsInt();
        r.readyVotes.addAll(readUuids(o.getAsJsonArray("ready")));
        for (JsonElement el : o.getAsJsonArray("history")) {
            JsonObject h = el.getAsJsonObject();
            r.history.add(new SiegeRecord.HistoryEntry(UUID.fromString(h.get("event").getAsString()),
                    h.get("template").getAsString(), SiegeOutcome.valueOf(h.get("outcome").getAsString()),
                    h.get("waves_cleared").getAsInt(), h.get("ended_at").getAsLong(), h.get("reason").getAsString()));
        }
        if (o.has("event")) {
            r.event = readEvent(o.getAsJsonObject("event"));
        }
        if (r.state.inEvent() != (r.event != null)) {
            throw new IllegalStateException("siege record " + r.settlementId + ": state " + r.state
                    + (r.event == null ? " without" : " with") + " an event");
        }
        return r;
    }

    private static SiegeRecord.ActiveEvent readEvent(JsonObject o) {
        String src = "saved siege event";
        SiegeRules rules = SiegeDataParser.parseRules(o.getAsJsonObject("rules"), src + " rules");
        SiegeTemplate t = SiegeDataParser.parseTemplate(o.getAsJsonObject("template"), src + " template");
        Map<String, EnemyDef> enemies = SiegeDataParser.parseEnemies(o.getAsJsonObject("enemies"), src + " enemies");
        JsonObject dj = o.getAsJsonObject("difficulty");
        DifficultySnapshot d = new DifficultySnapshot(dj.get("tier").getAsInt(), dj.get("victories").getAsInt(),
                dj.get("defenders").getAsInt(), dj.get("budget").getAsInt(), dj.get("per_wave").getAsInt());
        List<List<String>> plan = new ArrayList<>();
        for (JsonElement w : o.getAsJsonArray("plan")) {
            List<String> ids = new ArrayList<>();
            for (JsonElement id : w.getAsJsonArray()) {
                if (!enemies.containsKey(id.getAsString())) {
                    throw new IllegalStateException(src + ": plan references unknown enemy " + id.getAsString());
                }
                ids.add(id.getAsString());
            }
            plan.add(ids);
        }
        if (plan.size() != t.waves().size()) {
            throw new IllegalStateException(src + ": plan has " + plan.size() + " waves, template " + t.waves().size());
        }
        var ev = new SiegeRecord.ActiveEvent(UUID.fromString(o.get("id").getAsString()), rules, t, enemies, d, plan,
                o.get("launched_at").getAsLong());
        ev.waveIndex = o.get("wave_index").getAsInt();
        ev.stateTicks = o.get("state_ticks").getAsInt();
        ev.eventTicks = o.get("event_ticks").getAsLong();
        ev.spawnCursor = o.get("spawn_cursor").getAsInt();
        ev.spawnFailures = o.get("spawn_failures").getAsInt();
        ev.absentTicks = o.get("absent_ticks").getAsInt();
        ev.coreHp = o.get("core_hp").getAsInt();
        ev.wavesCleared = o.get("waves_cleared").getAsInt();
        ev.nextSlot = o.get("next_slot").getAsInt();
        ev.requeues = o.get("requeues").getAsInt();
        if (o.has("outcome")) {
            ev.outcome = SiegeOutcome.valueOf(o.get("outcome").getAsString());
        }
        ev.outcomeReason = o.get("outcome_reason").getAsString();
        for (JsonElement el : o.getAsJsonArray("alive")) {
            JsonObject a = el.getAsJsonObject();
            ev.alive.put(UUID.fromString(a.get("entity").getAsString()), new SiegeRecord.Unit(a.get("enemy").getAsString()));
        }
        for (JsonElement el : o.getAsJsonArray("requeue")) {
            ev.requeue.add(el.getAsString());
        }
        for (JsonElement el : o.getAsJsonArray("nodes")) {
            JsonObject n = el.getAsJsonObject();
            ev.nodes.put(n.get("id").getAsString(), new SiegeRecord.NodeState(n.get("id").getAsString(),
                    NodeKind.valueOf(n.get("kind").getAsString()), n.get("max_hp").getAsInt(), n.get("hp").getAsInt()));
        }
        ev.participants.addAll(readUuids(o.getAsJsonArray("participants")));
        ev.waveParticipants.addAll(readUuids(o.getAsJsonArray("wave_participants")));
        if (ev.waveIndex < 0 || ev.waveIndex >= plan.size()) {
            throw new IllegalStateException(src + ": wave_index out of range");
        }
        return ev;
    }

    private static JsonArray uuids(java.util.Collection<UUID> ids) {
        JsonArray a = new JsonArray();
        ids.stream().map(UUID::toString).sorted().forEach(a::add);
        return a;
    }

    private static List<UUID> readUuids(JsonArray a) {
        List<UUID> out = new ArrayList<>();
        a.forEach(e -> out.add(UUID.fromString(e.getAsString())));
        return out;
    }
}
