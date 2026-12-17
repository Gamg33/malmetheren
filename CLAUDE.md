# Living World project — coding agent instructions
Read docs/LIVING_WORLD_MASTER_PLAN.md (move the supplied master plan there on repo initialization). It defines the intended game, candidate mods, implementation phases and acceptance tests. It is not proof of implementation.

## Non-negotiables
- Target Minecraft Java 1.21.1 / NeoForge / Java 21; Create + Sable + Create Aeronautics required. Pin exact mutually compatible files from actual project metadata. Never silently upgrade loader/game/mods.
- Build original content with real-time D&D-inspired archetypes. No spell slots, no second mana authority if Iron's spells is used. Use existing APIs/assets according to licenses, not copies of other games or unauthorized assets.
- Authoritative logic and validation on dedicated server; client UI is a view/request mechanism. Validate ownership, target, resource, rate, dimensions, bounds and player state.
- Build modular features into one mod first. Data-driven definitions; stable identifiers; versioned persistent records; explicit migrations and rollback.
- Worldgen immutable once production seed is locked. Never edit production saves, destructive config or user files without explicit approval and backup.
- No offline siege destruction; no compulsory covenant; persistent event state; reward claims idempotent; no reset of persistent player property.
- Do not invent mod APIs. Inspect pinned source or developer docs, compile a spike, then add an adapter. Report unsupported behavior and fallback. Never claim tests run unless actually run.
- Keep generated binaries and live worlds, credentials, API keys, and private player data out of Git. Distribution must follow mod licenses; prefer artifact manifests.
- Do not implement all systems in one change; work on one bounded roadmap ticket at a time.

## Workflow for each ticket
1. State ticket ID, acceptance criteria, dependencies and impacted files.
2. Check repository status and existing work; avoid overwriting unrelated changes.
3. Verify current upstream docs/source, version and license requirements; add ADR for major decisions.
4. Make a minimal implementation with pure logic tests, dedicated server integration scenario and data migration tests where relevant.
5. Compile and run tests; test two clients or explicit manual checklist for interactive features. Record exact commands, exit codes, actual results and remaining risks.
6. Update docs/compatibility, roadmap status, manifest and known issues. Commit only scoped change, keep branch clean.
7. Stop if incompatible versions, inaccessible artifacts or unsupported APIs prevent a valid result. Give next concrete experiment; don't fabricate success.

## Ticket P0-01 / P0-02 startup brief
Initialize repo following architecture from plan. Create NeoForge MDK-based project using official matching docs, Gradle wrapper, JDK 21, minimal mod ID agreed with owner, and simple health/diagnostics command. Create manifest schema and compatibility register. Setup staging launch/backup scripts and gitignore. Resolve actual compatible Create, Sable, Aeronautics releases and their dependencies; capture version IDs, hashes, source/URL, loader, side and license. No optional mods yet.
Gate: clean compile, dedicated boot and client join; actual two-client ship assemble, fly, chunk crossing, dismount/reconnect, cargo, dock and restart tests. If no GUI clients available, generate manual reproducible scenarios and mark them pending. Demonstrate restore using staging world. Do not advance to spell adapter or worldgen unless base is stable.

## Output expected at end of every task
- Ticket, status (pass / partial / blocked), files changed.
- Exact validated versions and tests actually performed.
- Screenshots/log excerpts if useful, known limitations, rollback instructions.
- Next ticket and any owner decision needed.
