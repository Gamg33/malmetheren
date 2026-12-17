# ADR 0001: Repository layout, mod id and package

- Status: accepted (mod id pending owner confirmation)
- Date: 2026-12-17

## Context
The master plan (section 11) proposes a monorepo holding the mod, pack config, ops scripts and docs, with one custom mod split into feature packages.

## Decision
- Follow the section 11 layout. The Gradle project lives in `game/` with its own wrapper.
- Mod id `livingworld`, matching the planned `/livingworld` admin command root. Package root `io.github.gamg33.livingworld`.
- Feature packages (`character`, `world`, `expedition`, `settlement`, `siege`, `defence`, `logistics`, `hollow`, `integration`, `network`, `client`) exist as empty placeholders so later tickets land in agreed places.
- Pure logic is kept free of Minecraft classes where practical so it can be unit tested with plain JUnit.

## Consequences
Renaming the mod id later is cheap now and expensive after any world has saved data under it. Confirm before P1-01.
