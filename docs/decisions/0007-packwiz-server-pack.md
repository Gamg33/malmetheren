# ADR 0007: The server pack is a packwiz pack resolved from one text list

- Status: proposed
- Date: 2026-12-19

## Context
Friends need one pack that clients and the dedicated server both install, and the owner wants adding a mod later
to be easy. CLAUDE.md requires exact pins, no silent upgrades, layered testing, and no redistribution of jars.
The cloud dev host cannot reach Modrinth or the NeoForge maven; GitHub Actions can.

## Decision
- `pack/` is a packwiz 1.1.0 pack. Players use Prism Launcher with packwiz-installer-bootstrap as a pre-launch
  command; the server runs packwiz-installer-bootstrap in server mode before each start. Both download from
  Modrinth URLs recorded with sha512 hashes, so no jar is re-hosted.
- `pack/mods.txt` is the only hand-edited list: `<layer> <slug> <version>`. `ops/pack/resolve.py` turns it into
  `pack/mods/*.pw.toml`, adding required Modrinth dependencies in the parent's layer. `latest` resolves once and
  then stays frozen; upgrades are an explicit version or the workflow's `upgrade` input.
- `ops/pack/build_index.py` writes `index.toml` (same format as `packwiz refresh`), so nobody needs the packwiz CLI,
  though it works on the pack too.
- `ops/pack/inspect_jars.py` regenerates `pack/manifest/mods.lock.json` (schema v1) and
  `docs/compatibility/PACK_VERSIONS.md` from the actual jars. The lock stays the audit record.
- CI boots a dedicated server for layers 0..N (master plan order: base, physics, combat, terrain, food) and
  restarts it once, then installs the pack through packwiz-installer and boots that. Pins are committed back on
  feature branches only.
- The Living World mod is server-only for now (commands only, no network payloads) and is not in the packwiz
  index until it has a stable download URL (a GitHub release); the server installs the jar directly.

## Consequences
- Adding a Modrinth mod is one line plus a CI run. CurseForge-only mods need a hand-written metafile.
- "Boot tested" is weaker than "verified": lock entries stay `candidate-unverified` until the in-game scenarios
  (airship, cannons, spells) are run by people.
- packwiz-installer-bootstrap is fetched from its latest GitHub release; it is an installer, not game code.
