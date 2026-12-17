# Roadmap status

| Ticket | Status | Notes |
|---|---|---|
| P0-01 Repo, ADRs, NeoForge mod, CI | **partial** | Scaffold, `/livingworld` command, CI, ops scripts written. Compile against NeoForge 21.1.268 and unit tests pass in GitHub Actions (run 50142535790). Dedicated boot and client join not yet run. |
| P0-02 Create/Sable/Aeronautics lock | **blocked** | Versions identified from Aeronautics 1.3.3 source; release jars, hashes and in-game ship tests pending. See docs/compatibility/COMPATIBILITY_REGISTER.md. |
| P0-03 Combat and spell integration spike | not started | Hook points identified from Iron's source (ADR 0004); adapter, jar pin and in-game tests pending. |
| P1-02 Class prototypes | **partial (data + logic only)** | Owner asked for it early (2026-12-17). 12 classes / 24 paths as validated data, cast gate, progression, budget report, 38 unit tests. Not wired into the game: needs P0-03. See docs/design/CLASS_SYSTEM.md. |
| other P0-04 .. P4-03 | not started | Do not start until P0-01 and P0-02 pass. |
