#!/bin/bash
# Packs this folder into ONE self-extracting installer you can scp to the server and run.
#   ops/home-server/build_installer.sh <out-file> [--demo-zip <livingworld_demo_datapack.zip>]
# The demo datapack is a build output (not in git), so it is embedded only when you pass it.
set -euo pipefail
HERE="$(cd "$(dirname "$0")" && pwd)"
OUT="${1:?usage: $0 <out-file> [--demo-zip path]}"; shift
DEMO=""; [ "${1:-}" = "--demo-zip" ] && DEMO="${2:?missing zip path}"
{
  echo '#!/bin/bash'
  echo '# Living World Minecraft server installer (self-extracting). Run:  bash install-minecraft.sh'
  echo 'set -euo pipefail'
  echo 'STAGE="$(mktemp -d)"; trap '"'"'rm -rf "$STAGE"'"'"' EXIT'
  cd "$HERE"
  for f in install.sh minecraft-server/docker-compose.yml minecraft-server/env.template MinecraftServerScripts/*.sh Desktop/*.desktop; do
    grep -q '^__LW_EOF__$' "$f" && { echo "delimiter clash in $f" >&2; exit 1; }
    echo "mkdir -p \"\$STAGE/$(dirname "$f")\"; cat > \"\$STAGE/$f\" <<'__LW_EOF__'"
    cat "$f"
    echo '__LW_EOF__'
  done
  if [ -n "$DEMO" ]; then
    echo 'mkdir -p "$STAGE/datapacks"; base64 -d > "$STAGE/datapacks/livingworld_demo_datapack.zip" <<'"'"'__LW_EOF__'"'"
    base64 -w 76 "$DEMO"
    echo '__LW_EOF__'
  fi
  echo 'bash "$STAGE/install.sh" "$STAGE"'
} > "$OUT"
chmod +x "$OUT"
echo "wrote $OUT ($(du -h "$OUT" | cut -f1))"
