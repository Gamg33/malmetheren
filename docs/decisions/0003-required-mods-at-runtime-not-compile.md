# ADR 0003: Create, Sable and Aeronautics are pack requirements, not compile dependencies (for now)

- Status: accepted
- Date: 2026-12-17

## Context
The pack requires Create, Sable and Create Aeronautics. Our mod does not call their APIs yet. Declaring them as hard
dependencies in `neoforge.mods.toml` would stop `runServer`/`runClient` from starting until all jars are wired into
the dev runtime, and would invite unverified API use.

## Decision
- The pack lock (`pack/manifest/mods.lock.json`) is the source of truth for required mods and exact artifacts.
- `/livingworld diagnostics` checks at runtime that each required mod is loaded and matches the pinned version.
- When an `integration/` adapter first calls one of their APIs, add the mod as a `compileOnly` dependency from its
  official maven, declare it in `neoforge.mods.toml`, and write an ADR for that adapter.

## Consequences
A server can boot without Create present; diagnostics will report NOT HEALTHY. That is intended during P0.
