# P0-01 boot checklist

Record for every run: date, machine, commit, exact command, exit code, attached log excerpt.

| # | Step | Expected | Result |
|---|---|---|---|
| 1 | `cd game && ./gradlew build` | BUILD SUCCESSFUL, 4 unit tests pass | PASS 2026-12-17, GitHub Actions run 50142535790 (commit 92690f1) |
| 2 | `./gradlew runServer` (dev dedicated server) | Reaches "Done", log contains `[livingworld] constructed`, no client-class crash | pending |
| 3 | In server console: `livingworld diagnostics` | Lists 4 required mods (MISSING in bare dev env), Overall NOT HEALTHY | pending |
| 4 | `./gradlew runClient`, join the dev server | Joins, `/livingworld version` works for non-op | pending |
| 5 | Non-op runs `/livingworld diagnostics` | Command unavailable (permission 2) | pending |
