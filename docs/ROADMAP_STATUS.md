# Roadmap status

| Ticket | Status | Notes |
|---|---|---|
| P0-01 Repo, ADRs, NeoForge mod, CI | **partial** | Scaffold, `/livingworld` command, CI, ops scripts written. Compile against NeoForge 21.1.268 and unit tests pass in GitHub Actions (run 50142535790). Dedicated boot and client join not yet run. |
| P0-02 Create/Sable/Aeronautics lock | **blocked** | Versions identified from Aeronautics 1.3.3 source; release jars, hashes and in-game ship tests pending. See docs/compatibility/COMPATIBILITY_REGISTER.md. |
| LM-01 Landmark first passes (atlas 01-24) | **partial** | Generator, validator, previews and all 24 templates done (ADR 0004, docs/world/LANDMARK_REGISTER.md). In-game placement check pending. Not wired into worldgen. |
| P0-03 .. P4-03 | not started | Do not start until P0-01 and P0-02 pass. |
