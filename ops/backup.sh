#!/usr/bin/env bash
# Snapshot a server directory (world, config, defaultconfigs, mods list) into $BACKUP_DIR.
# Refuses to run while the server is up unless --hot is given (then you must run save-off/save-all first).
set -euo pipefail
. "$(dirname "$0")/common.sh"

SRC="${1:-$STAGING_DIR}"; MODE="${2:-}"
[ -d "$SRC" ] || die "source $SRC does not exist"
if server_running "$SRC" && [ "$MODE" != "--hot" ]; then
  die "server in $SRC is running; stop it, or run 'save-off' + 'save-all flush' in console and pass --hot"
fi

mkdir -p "$BACKUP_DIR"
STAMP="$(date -u +%Y%m%dT%H%M%SZ)"
NAME="$(basename "$SRC")-$STAMP"
OUT="$BACKUP_DIR/$NAME.tar.gz"

INCLUDE=()
for p in world config defaultconfigs kubejs server.properties; do [ -e "$SRC/$p" ] && INCLUDE+=("$p"); done
[ ${#INCLUDE[@]} -gt 0 ] || die "nothing to back up in $SRC"

# Record exactly which mod jars were installed, so a restore can be matched with the same binaries.
# Written next to the archive so the source directory is never modified.
if [ -d "$SRC/mods" ]; then (cd "$SRC/mods" && sha256sum ./*.jar 2>/dev/null || true) > "$BACKUP_DIR/$NAME.mods.sha256"; fi

tar -C "$SRC" -czf "$OUT.partial" "${INCLUDE[@]}"
mv "$OUT.partial" "$OUT"
sha256sum "$OUT" > "$OUT.sha256"
echo "backup written: $OUT"
