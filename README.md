# Living World

Custom NeoForge mod and pack tooling for the Living World (working title *The Shattered Realms*) Minecraft server.
Design: [docs/LIVING_WORLD_MASTER_PLAN.md](docs/LIVING_WORLD_MASTER_PLAN.md). Agent rules: [CLAUDE.md](CLAUDE.md).

| Path | What lives there |
|---|---|
| `game/` | NeoForge 1.21.1 mod `livingworld` (ModDevGradle, pinned Gradle wrapper) |
| `docs/decisions/` | Architecture decision records |
| `docs/compatibility/` | Compatibility register and test reports |
| `pack/manifest/` | `mods.lock.json`: exact mod artifacts, hashes, licenses, evidence |
| `ops/` | Staging start, backup, restore, manifest validation |
| `tests/` | Multiplayer and compatibility scenarios (manual checklists) |

## Build

Requires JDK 21.

```bash
cd game
./gradlew build          # compile + unit tests
./gradlew runServer      # dev dedicated server
./gradlew runClient      # dev client
```

In game: `/livingworld version` (anyone) and `/livingworld diagnostics` (op level 2) report versions,
tick time and whether Create, Sable, Simulated and Aeronautics are present at the pinned versions.

## Status

See [docs/ROADMAP_STATUS.md](docs/ROADMAP_STATUS.md). Nothing is verified in game yet.
