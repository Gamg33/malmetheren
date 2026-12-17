# mods.lock.json schema (v1)

Top level: `schemaVersion` (1), `generatedAt`, `platform {minecraft, loader, loaderVersion, java}`, `mods[]`.

Each mod entry:

| Field | Required | Meaning |
|---|---|---|
| `id` | yes | Stable key in this file (kebab-case) |
| `name` | yes | Display name |
| `modId` | yes | NeoForge mod id from the jar's `neoforge.mods.toml` |
| `version` | yes | Exact published version string |
| `loader` | yes | `neoforge` |
| `side` | yes | `both`, `client`, `server` |
| `required` | yes | Is the pack invalid without it |
| `status` | yes | `verified`, `candidate-unverified`, `rejected` |
| `license` | yes | License as read from the project/jar; note redistribution limits |
| `sha512` | if verified | Hash of the exact file |
| `source` | yes | `project`, optional `modrinthProjectId`, `mavenCoordinate`, `sourceRepo`, `sourceCommit`; `downloadUrl` required if verified |
| `evidence` | recommended | What the version claim is based on |
| `dependencies[]` | yes (may be empty) | `{id, range}` referring to other entries' `id` |

Validate with `python3 ops/validate_manifest.py pack/manifest/mods.lock.json` (also runs in CI).
Jars themselves are never committed; the lock is the distribution manifest.
