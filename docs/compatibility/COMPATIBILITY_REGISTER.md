# Compatibility register

Status values: **verified** (jar hash recorded and in-game test evidence linked), **candidate-unverified** (public or source evidence only), **rejected** (with reason).
Machine-readable copy: `pack/manifest/mods.lock.json`. Last updated 2026-12-17.

## Baseline (P0-02)

| Mod | mod id | Version | Status | Evidence | License |
|---|---|---|---|---|---|
| Create Aeronautics (bundled jar) | `aeronautics_bundled` (+ `aeronautics`, `simulated`, `offroad` inside) | 1.3.3+mc1.21.1 | candidate-unverified | Source repo Creators-of-Aeronautics/Simulated-Project @ 1080f2a (2026-11-20): `mod_version=1.3.3`, `neoforge_version=21.1.247` | Code MIT, assets All Rights Reserved |
| Create | `create` | 6.0.10 (maven build 6.0.10-280) | candidate-unverified | Aeronautics declares `create [6.0.10,)` and builds against 6.0.10-280 | MIT code (verify) |
| Sable | `sable` | 2.0.4 (maven build 2.0.4-37) | candidate-unverified | Aeronautics declares `sable [2.0.0,3.0.0)` and builds against 2.0.4-37 | unknown, check |
| Veil | `veil` | 4.3.2? | open question | Aeronautics compiles against Veil 4.3.2 and excludes it from Sable's transitive deps. Unknown whether players must install it separately or Sable bundles it. | unknown |
| Flywheel / Ponder | | 1.0.6 / 1.0.81 | open question | Normally bundled inside Create 6; confirm from the Create jar | |

## Combat and magic (P0-03, not in the pack lock yet)

| Mod | mod id | Version | Status | Evidence | License |
|---|---|---|---|---|---|
| Iron's Spells 'n Spellbooks | `irons_spellbooks` | 1.21.1-3.16.4 (branch `1.21` @ c636928, 2026-12-15) | candidate-unverified | Source read for ADR 0004; spell defaults extracted to `livingworld_irons_catalog/spells.json`. Release jar, hash and its dependencies (GeckoLib 4.7.5.1, Curios 9.5.1, player-animator 2.0.1, irons_lib 2.1.0) not yet resolved. Built against NeoForge 21.1.228. | All Rights Reserved; addon use of code allowed, assets may not be reused |

## How an entry becomes verified
1. Download the exact file from Modrinth or CurseForge; record URL, file id, sha512.
2. Open the jar: read `META-INF/neoforge.mods.toml` and `META-INF/jarjar/metadata.json`; record declared dependency ranges and bundled jars.
3. Boot a dedicated server with only the baseline set; attach `latest.log`.
4. Run the scenarios in `tests/scenarios/P0-02-airship-baseline.md` with two clients; record results.
5. Flip `status` to `verified` in the lock and run `python3 ops/validate_manifest.py`.

## Open blockers
- The cloud build host that produced this scaffold could not reach `maven.neoforged.net` or `api.modrinth.com`, so no NeoForge compile and no jar download/hash happened there. GitHub Actions CI or a local machine can do both.
- Release-vs-source drift: source at 1080f2a says 1.3.3 but the repo has no tags, so it is not proven to equal the published 1.3.3 jar.

## Reject list
(none yet)
