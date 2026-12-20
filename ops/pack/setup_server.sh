#!/usr/bin/env bash
# Set up (or update) a Living World dedicated server in an EMPTY or previously-set-up directory.
#
#   ops/pack/setup_server.sh <server-dir> [--pack-url URL] [--livingworld-jar PATH] [--demo] [--quest-datapack]
#
# What it does
#   1. checks Java 21
#   2. installs NeoForge (version from pack/pack.toml) with the official installer
#   3. downloads packwiz-installer-bootstrap and writes start.sh, which syncs the mod list from the pack URL
#      and then starts the server. Every restart picks up mods added to pack/mods.txt (after CI pins them).
#   4. writes server.properties defaults (allow-flight=true is REQUIRED: airship passengers otherwise get kicked)
#   5. optional: copies the Living World mod jar into mods/
#   6. optional --demo: makes a separate flat world "hall_demo" with the Hall of Beginnings datapack
#   7. optional --quest-datapack: copies (or updates) the questline helper datapack livingworld_quests into the
#      world's datapacks folder (landmark discovery markers; the quest book itself syncs through packwiz)
# It never writes eula.txt (you accept the Minecraft EULA yourself) and never touches an existing world, except
# that --quest-datapack replaces only the datapacks/livingworld_quests folder inside it.
set -euo pipefail

REPO_DIR="$(cd "$(dirname "$0")/../.." && pwd)"
DIR=""; PACK_URL="https://raw.githubusercontent.com/Gamg33/malmetheren/main/pack/pack.toml"; LWJAR=""; DEMO=0; QDP=0
while [ $# -gt 0 ]; do
  case "$1" in
    --pack-url) PACK_URL="$2"; shift 2 ;;
    --livingworld-jar) LWJAR="$2"; shift 2 ;;
    --demo) DEMO=1; shift ;;
    --quest-datapack) QDP=1; shift ;;
    -h|--help) sed -n 2,18p "$0"; exit 0 ;;
    *) [ -z "$DIR" ] && DIR="$1" || { echo "unexpected argument $1"; exit 2; }; shift ;;
  esac
done
[ -n "$DIR" ] || { echo "usage: $0 <server-dir> [--pack-url URL] [--livingworld-jar PATH] [--demo] [--quest-datapack]"; exit 2; }

NEO=$(sed -n 's/^neoforge = "\(.*\)"/\1/p' "$REPO_DIR/pack/pack.toml")
JAVA="${JAVA_BIN:-java}"
"$JAVA" -version 2>&1 | grep -q 'version "21' || { echo "Java 21 is required (found: $("$JAVA" -version 2>&1 | head -1)). Set JAVA_BIN or install Temurin 21."; exit 1; }

mkdir -p "$DIR"; cd "$DIR"
if [ ! -d "libraries/net/neoforged/neoforge/$NEO" ]; then
  echo "Installing NeoForge $NEO server..."
  curl -fsSL -o neoforge-installer.jar "https://maven.neoforged.net/releases/net/neoforged/neoforge/$NEO/neoforge-$NEO-installer.jar"
  "$JAVA" -jar neoforge-installer.jar --installServer . > neoforge-installer.log 2>&1 || { tail -30 neoforge-installer.log; exit 1; }
  rm -f neoforge-installer.jar
fi

[ -f packwiz-installer-bootstrap.jar ] || curl -fsSL -o packwiz-installer-bootstrap.jar \
  https://github.com/packwiz/packwiz-installer-bootstrap/releases/latest/download/packwiz-installer-bootstrap.jar

cat > start.sh <<EOF
#!/usr/bin/env bash
# Sync mods from the pack, then start the server. Edit PACK_URL to follow another branch.
cd "\$(dirname "\$0")"
PACK_URL="$PACK_URL"
"$JAVA" -jar packwiz-installer-bootstrap.jar -g -s server "\$PACK_URL" || echo "WARNING: pack sync failed; starting with the mods already installed"
exec ./run.sh --nogui
EOF
chmod +x start.sh

[ -f user_jvm_args.txt ] && grep -q '^-Xmx' user_jvm_args.txt || echo "-Xms4G -Xmx${SERVER_XMX:-8G}" >> user_jvm_args.txt

if [ ! -f server.properties ]; then
  cat > server.properties <<'EOF'
motd=Living World
online-mode=true
white-list=true
enforce-whitelist=true
allow-flight=true
difficulty=normal
view-distance=10
simulation-distance=8
spawn-protection=0
max-tick-time=-1
EOF
  echo "wrote server.properties (whitelist ON: add friends with /whitelist add <name>)"
fi

if [ -n "$LWJAR" ]; then mkdir -p mods; cp -f "$LWJAR" mods/; echo "installed $(basename "$LWJAR")"; fi

if [ "$DEMO" = 1 ]; then
  SRC="$REPO_DIR/pack/datapacks/livingworld_demo"
  [ -d "$SRC" ] || { echo "Hall of Beginnings datapack not found at $SRC (it arrives with the demo-map pull request)"; exit 1; }
  sed -i.bak -e '/^level-name=/d' -e '/^level-type=/d' -e '/^generator-settings=/d' server.properties
  cat >> server.properties <<'EOF'
level-name=hall_demo
level-type=minecraft\:flat
generator-settings={"layers"\:[{"block"\:"minecraft\:bedrock","height"\:1},{"block"\:"minecraft\:stone","height"\:124},{"block"\:"minecraft\:dirt","height"\:3},{"block"\:"minecraft\:grass_block","height"\:1}],"biome"\:"minecraft\:plains"}
EOF
  mkdir -p hall_demo/datapacks; rm -rf hall_demo/datapacks/livingworld_demo; cp -r "$SRC" hall_demo/datapacks/
  echo "demo world 'hall_demo' prepared: after first start, as an op run /function lwdemo:setup"
  echo "to go back to the real world, set level-name=world in server.properties"
fi

if [ "$QDP" = 1 ]; then
  QSRC="$REPO_DIR/pack/datapacks/livingworld_quests"
  LEVEL=$(sed -n 's/^level-name=//p' server.properties 2>/dev/null | tail -1); LEVEL="${LEVEL:-world}"
  mkdir -p "$LEVEL/datapacks"; rm -rf "$LEVEL/datapacks/livingworld_quests"; cp -r "$QSRC" "$LEVEL/datapacks/"
  echo "questline datapack installed in $LEVEL/datapacks (run /reload if the server is running)."
  echo "At each placed landmark, an op runs /function lwq:site/<id>/arm once (list: /function lwq:admin/list_sites)."
fi

echo
echo "Next: read https://aka.ms/MinecraftEULA, then: echo eula=true > $DIR/eula.txt"
echo "Start: $DIR/start.sh   (first start downloads every mod, a few minutes)"
