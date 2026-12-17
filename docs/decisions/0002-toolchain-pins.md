# ADR 0002: Toolchain pins

- Status: accepted
- Date: 2026-12-17

## Decision
| Component | Pin | Source |
|---|---|---|
| Minecraft | 1.21.1 | plan |
| NeoForge | 21.1.268 | official NeoForgeMDKs/MDK-1.21.1-ModDevGradle @ 6440947d (2026-12-09) |
| ModDevGradle | 2.0.150 | same MDK |
| Gradle wrapper | 9.2.1 (wrapper jar sha256 7d3a4ac4de1c32b59bc6a4eb8ecb8e612ccd0cf1ae1e99f66902da64df296172) | same MDK |
| Parchment | 1.21.1 / 2024.11.17 | same MDK |
| Java | 21 | plan, MDK |

Aeronautics 1.3.3 builds against NeoForge 21.1.247 and declares `neoforge >= 21.1.247`, so 21.1.268 satisfies it. This still has to be proven by a real boot.

## Rules
Never bump any of these without a new ADR, a staging boot and the P0-02 scenarios re-run.
