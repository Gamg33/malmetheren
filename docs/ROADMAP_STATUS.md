# Roadmap status

| Ticket | Status | Notes |
|---|---|---|
| P0-01 Repo, ADRs, NeoForge mod, CI | **partial** | Scaffold, `/livingworld` command, CI, ops scripts written. Compile against NeoForge 21.1.268 and unit tests pass in GitHub Actions (run 50142535790). Dedicated boot and client join not yet run. |
| P0-02 Create/Sable/Aeronautics lock | **blocked** | Versions identified from Aeronautics 1.3.3 source; release jars, hashes and in-game ship tests pending. See docs/compatibility/COMPATIBILITY_REGISTER.md. |
| PACK-01 Playable server pack (packwiz) | **partial** | `pack/mods.txt` layers 1-4 pinned; CI boots a dedicated server per layer and restarts it, installs through packwiz-installer and boots it (all pass, see docs/compatibility/PACK_VERSIONS.md). Headless client launch added. In-game airship/cannon/spell checks still need players. Guide: docs/SERVER_PACK.md. |
| P2-02 Siege core (scheduler, 3-wave siege) | **partial (logic + data + persistence + admin commands)** | Owner asked for it early (2026-12-18). Covenant, scheduling, difficulty, wave planner, objective HP, reward ledger, save format; 42 unit tests. Not playable yet: needs settlement charter (P2-01) and the in-world adapter. See docs/design/SIEGE_SYSTEM.md. |
| P2-03 Defences (tower defence) | **prototype playable (vanilla datapack)** | Owner wants Dungeon Defenders style (2026-12-18): pads, lanes, 7 tower types, 3-tier upgrades, engineer builder role, crewing. See docs/design/DEFENCE_SYSTEM.md. Playable prototype: pack/datapacks/livingworld_towers (docs/demo/SIEGE_TOWERS.md), dedicated-server test 25/25. Mod version not started. |
| other P0-03 .. P4-03 | not started | Do not start until P0-01 and P0-02 pass. |
