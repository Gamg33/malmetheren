# P2-02 siege core: dedicated-server checklist (pending, not yet run)

Run on a staging world only (`ops/start-staging.sh`). Record exact commands, output and log lines.

1. Boot dedicated server. Log shows `[siege] loaded 8 enemies, 2 templates` and `[siege] 0 siege record(s) loaded`.
2. `/livingworld siege rules` as op: lists `covenant_full, covenant_mvp`, default `covenant_mvp`, 48h / 72h cadence.
3. `/livingworld siege plan covenant_mvp 3 0 2 7` twice: identical output; wave 3 contains `ember_warlord`.
4. As non-op player: `/livingworld siege status` is refused.
5. Break a siege file in a datapack (e.g. cost 3) and `/reload`: log shows `siege data rejected, keeping previous`;
   `/livingworld siege rules` still works and shows the error line.
6. Stop and restart: `livingworld_siege.dat` exists in `world/data/`, no errors.
7. Copy a `livingworld_siege.dat` with `schema_version` 99 into a staging world: server logs `sieges disabled`, the
   file is unchanged after a save-all and stop (compare checksums).
