# Roadmap status

| Ticket | Status | Notes |
|---|---|---|
| P0-01 Repo, ADRs, NeoForge mod, CI | **partial** | Scaffold, `/livingworld` command, CI, ops scripts written. Compile against NeoForge 21.1.268 and unit tests pass in GitHub Actions (run 50142535790). Dedicated boot and client join not yet run. |
| P0-02 Create/Sable/Aeronautics lock | **blocked** | Versions identified from Aeronautics 1.3.3 source; release jars, hashes and in-game ship tests pending. See docs/compatibility/COMPATIBILITY_REGISTER.md. |
| PACK-01 Playable server pack (packwiz) | **partial** | `pack/mods.txt` layers 1-4 pinned; CI boots a dedicated server per layer and restarts it, installs through packwiz-installer and boots it (all pass, see docs/compatibility/PACK_VERSIONS.md). Headless client launch added. In-game airship/cannon/spell checks still need players. Guide: docs/SERVER_PACK.md. |
| QUEST-01 Start-to-end questline (quest book) | **partial** | 24 chapters, 371 quests on Odyssey Quests, generated from `pack/questline/` (ADR 0008, docs/design/QUESTLINE.md). Generator tests and id/boot checks in CI. Mod systems (classes, expeditions, towns, sieges, routes) are event bridges with honour-system fallback until their tickets land. Not yet played in a real client. |
| P0-03 .. P4-03 | not started | Do not start until P0-01 and P0-02 pass. |
