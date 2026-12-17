#!/usr/bin/env bash
# Restore a backup archive into an EMPTY target directory (default: a fresh staging restore dir).
# It will not overwrite a non-empty directory. Production restores are a manual, reviewed step.
set -euo pipefail
. "$(dirname "$0")/common.sh"

ARCHIVE="${1:-}"; TARGET="${2:-$REPO_ROOT/staging/restore-$(date -u +%Y%m%dT%H%M%SZ)}"
[ -f "$ARCHIVE" ] || die "usage: restore.sh <backup.tar.gz> [empty-target-dir]"
if [ -f "$ARCHIVE.sha256" ]; then
  (cd "$(dirname "$ARCHIVE")" && sha256sum -c "$(basename "$ARCHIVE").sha256" >/dev/null) || die "checksum mismatch for $ARCHIVE"
else
  echo "warning: no checksum file next to $ARCHIVE" >&2
fi
if [ -e "$TARGET" ] && [ -n "$(ls -A "$TARGET")" ]; then die "target $TARGET is not empty; refusing to overwrite"; fi

mkdir -p "$TARGET"
tar -C "$TARGET" -xzf "$ARCHIVE"
echo "restored into $TARGET"
MODS_LIST="${ARCHIVE%.tar.gz}.mods.sha256"
[ -f "$MODS_LIST" ] && echo "install the exact mod jars listed in $MODS_LIST before starting"
exit 0
