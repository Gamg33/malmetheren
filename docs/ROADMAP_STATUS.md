# Roadmap status

| Ticket | Status | Notes |
|---|---|---|
| P0-01 Repo, ADRs, NeoForge mod, CI | **partial** | Scaffold, `/livingworld` command, CI, ops scripts written. Compile against NeoForge 21.1.268 and unit tests pass in GitHub Actions (run 50142535790). Dedicated boot and client join not yet run. |
| P0-02 Create/Sable/Aeronautics lock | **blocked** | Versions identified from Aeronautics 1.3.3 source; release jars, hashes and in-game ship tests pending. See docs/compatibility/COMPATIBILITY_REGISTER.md. |
| DEMO-01 Hall of Beginnings demo (vanilla datapack) | **pass (bots), manual pending** | Playable onboarding prototype, see docs/demo/HALL_OF_BEGINNINGS.md and ADR 0006. Built and tested on a vanilla 1.21.1 dedicated server in CI by two mineflayer bots. Human two-client run pending. Not part of the mod. |
| P0-03 .. P4-03 | not started | Do not start until P0-01 and P0-02 pass. |
