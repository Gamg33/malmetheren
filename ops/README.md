# Ops scripts (staging only)

- `start-staging.sh`: run the NeoForge server installed in `staging/server` (install with the official NeoForge installer `--installServer`; accept the EULA yourself).
- `backup.sh [server-dir] [--hot]`: tar.gz of world/config/defaultconfigs/kubejs/server.properties plus a sha256 and a list of installed mod jar hashes. Refuses while running unless `--hot` (run `save-off` and `save-all flush` first).
- `restore.sh <archive> [empty-dir]`: verifies checksum, restores only into an empty directory.
- `validate_manifest.py`: checks `pack/manifest/mods.lock.json`.

Settings live in `ops/local.env` (git-ignored): `STAGING_DIR`, `BACKUP_DIR`, `JAVA_BIN`, `SERVER_XMX`.
These scripts never touch production. Production backup/restore is a separate, reviewed procedure.
