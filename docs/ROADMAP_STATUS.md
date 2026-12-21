# Roadmap status

| Ticket | Status | Notes |
|---|---|---|
| P0-01 Repo, ADRs, NeoForge mod, CI | **partial** | Scaffold, `/livingworld` command, CI, ops scripts written. Compile against NeoForge 21.1.268 and unit tests pass in GitHub Actions (run 50142535790). Dedicated boot and client join not yet run. |
| P0-02 Create/Sable/Aeronautics lock | **blocked** | Versions identified from Aeronautics 1.3.3 source; release jars, hashes and in-game ship tests pending. See docs/compatibility/COMPATIBILITY_REGISTER.md. |
| PACK-01 Playable server pack (packwiz) | **partial** | `pack/mods.txt` layers 1-4 pinned; CI boots a dedicated server per layer and restarts it, installs through packwiz-installer and boots it (all pass, see docs/compatibility/PACK_VERSIONS.md). Headless client launch added. In-game airship/cannon/spell checks still need players. Guide: docs/SERVER_PACK.md. |
| DEMO-01 Hall of Beginnings demo (vanilla datapack) | **pass (bots), manual pending** | Playable onboarding prototype, see docs/demo/HALL_OF_BEGINNINGS.md and ADR 0006. Built and tested on a vanilla 1.21.1 dedicated server in CI by two mineflayer bots. Human two-client run pending. Not part of the mod. |
| DEMO-02 Settlement mode on real terrain | **pass (CI self-test), manual pending** | `lwdemo:setup_settlement` builds the hall on a carved plateau on a normal world (3 seeds, vanilla 1.21.1). Not yet run on ATM10 Aeronautics. |
| P0-03 .. P4-03 | not started | Do not start until P0-01 and P0-02 pass. |
