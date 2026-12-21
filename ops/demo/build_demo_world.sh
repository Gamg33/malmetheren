#!/usr/bin/env bash
# Build the Hall of Beginnings demo world on a real vanilla 1.21.1 dedicated server and self-test it.
#
#   ops/demo/build_demo_world.sh <workdir>
#   TERRAIN=normal SEED=<seed> ops/demo/build_demo_world.sh <workdir>   settlement mode: normal terrain, the hall is
#        built on a carved plateau with lwdemo:setup_settlement (how the ATM10 Aeronautics server uses it)
#
# Needs: java 21, python3, curl, network access to piston-meta.mojang.com / piston-data.mojang.com.
# You accept the Minecraft EULA (https://aka.ms/MinecraftEULA) by running this script.
# Output: <workdir>/server (runnable server, online-mode=false for local bot tests),
#         <workdir>/livingworld-demo-world.zip (drop into .minecraft/saves) and <workdir>/server/logs/latest.log
set -euo pipefail
MC_VERSION="1.21.1"
REPO="$(cd "$(dirname "$0")/../.." && pwd)"
WORK="$(mkdir -p "${1:?usage: build_demo_world.sh <workdir>}" && cd "$1" && pwd)"
SERVER="$WORK/server"
mkdir -p "$SERVER/world/datapacks"

# 1. Fetch the exact server jar named by Mojang's manifest and verify its SHA-1.
if [ ! -f "$SERVER/server.jar" ]; then
  curl -fsSL https://piston-meta.mojang.com/mc/game/version_manifest_v2.json -o "$WORK/manifest.json"
  VURL=$(python3 -c "import json,sys; m=json.load(open(sys.argv[1])); print(next(v['url'] for v in m['versions'] if v['id']==sys.argv[2]))" "$WORK/manifest.json" "$MC_VERSION")
  curl -fsSL "$VURL" -o "$WORK/version.json"
  read -r JURL JSHA < <(python3 -c "import json,sys; d=json.load(open(sys.argv[1]))['downloads']['server']; print(d['url'], d['sha1'])" "$WORK/version.json")
  curl -fsSL "$JURL" -o "$SERVER/server.jar"
  echo "$JSHA  $SERVER/server.jar" | sha1sum -c -
fi

# 2. Fresh superflat world + datapack.
# Test exactly what is committed (git archive), not a fresh regeneration, so ignored or missing files show up.
rm -rf "$SERVER/world/datapacks/livingworld_demo"
mkdir -p "$SERVER/world/datapacks/livingworld_demo"
git -C "$REPO" archive HEAD pack/datapacks/livingworld_demo | tar -x -C "$WORK" 
cp -r "$WORK/pack/datapacks/livingworld_demo/." "$SERVER/world/datapacks/livingworld_demo/"
echo "eula=true" > "$SERVER/eula.txt"
TERRAIN="${TERRAIN:-flat}"
if [ "$TERRAIN" = normal ]; then
  SETUP=setup_settlement
  rm -rf "$SERVER/world/region" "$SERVER/world/level.dat"   # fresh terrain for every seed
  printf 'level-name=world\nlevel-type=minecraft\\:normal\nlevel-seed=%s\ngenerate-structures=true\n' "${SEED:-}" > "$SERVER/server.properties"
else
  SETUP=setup
cat > "$SERVER/server.properties" <<'PROPS'
level-name=world
level-type=minecraft\:flat
generator-settings={"layers"\:[{"block"\:"minecraft\:bedrock","height"\:1},{"block"\:"minecraft\:stone","height"\:124},{"block"\:"minecraft\:dirt","height"\:3},{"block"\:"minecraft\:grass_block","height"\:1}],"biome"\:"minecraft\:plains"}
generate-structures=false
PROPS
fi
cat >> "$SERVER/server.properties" <<'PROPS'
difficulty=normal
gamemode=survival
online-mode=false
spawn-protection=0
max-players=8
view-distance=8
simulation-distance=8
motd=Living World demo - Hall of Beginnings
enable-command-block=false
PROPS

# 3. Run the server, feed console commands once it is up, then stop it cleanly.
FIFO="$WORK/console"; rm -f "$FIFO"; mkfifo "$FIFO"
LOG="$SERVER/logs/latest.log"; rm -f "$LOG"
cd "$SERVER"
java -Xmx2G -jar server.jar nogui < "$FIFO" > "$WORK/stdout.log" 2>&1 &
PID=$!
exec 3>"$FIFO"
wait_for() { # pattern timeout
  for _ in $(seq 1 "$2"); do grep -q "$1" "$WORK/stdout.log" 2>/dev/null && return 0; kill -0 $PID 2>/dev/null || return 1; sleep 1; done; return 1; }
wait_for 'Done (' 240 || { cat "$WORK/stdout.log"; echo "server did not start"; exit 1; }
echo "datapack list" >&3
echo "function lwdemo:$SETUP" >&3
wait_for 'setup: build complete' 180 || { echo "setup did not complete"; }
sleep 2
echo "function lwdemo:test/selftest" >&3
sleep 2
if [ "$TERRAIN" = normal ]; then
  # Safe zone: a zombie summoned on the grounds must be swept away within a few seconds.
  echo 'summon minecraft:zombie 30 66 -60 {Tags:["lwd.sweeptest"],PersistenceRequired:1b}' >&3
  sleep 4
  echo 'execute unless entity @e[tag=lwd.sweeptest] run say [lwdemo-selftest] SWEEP PASS zombie removed from the grounds' >&3
  echo 'execute if entity @e[tag=lwd.sweeptest] run say [lwdemo-selftest] SWEEP FAIL zombie still on the grounds' >&3
  sleep 2
fi
if [ "${KEEP_RUNNING:-0}" = "1" ]; then
  echo "server left running (pid $PID); console fifo fd 3 held by this shell"
  echo $PID > "$WORK/server.pid"
  # hand the fifo to a holder process so the server keeps its stdin
  ( exec 4>"$FIFO"; while kill -0 $PID 2>/dev/null; do sleep 5; done ) &
  exit 0
fi
echo "save-all flush" >&3
sleep 3
echo "stop" >&3
exec 3>&-
wait $PID || true

# 4. Verdict from the log.
cat "$WORK/stdout.log"
FAIL=0
grep -E "Failed to load function|Couldn't load|Unknown or incomplete|Couldn't parse|ERROR\]" "$WORK/stdout.log" && FAIL=1
grep -q "SETUP FAILED" "$WORK/stdout.log" && FAIL=1
grep -q "\[lwdemo-selftest\] ALL PASS" "$WORK/stdout.log" || { echo "self-test did not pass"; FAIL=1; }
grep -q "file/livingworld_demo" "$WORK/stdout.log" || { echo "datapack not listed as enabled"; FAIL=1; }
if [ "$TERRAIN" = normal ]; then
  grep -q "safe zone on" "$WORK/stdout.log" || { echo "safe zone was not switched on"; FAIL=1; }
  grep -q "SWEEP PASS" "$WORK/stdout.log" || { echo "safe zone sweep did not remove the test zombie"; FAIL=1; }
fi

# 5. Package the world for single-player (no player data, no server config).
cd "$SERVER"
rm -rf "$WORK/pkg"; mkdir -p "$WORK/pkg"
cp -r world "$WORK/pkg/Living World Demo"
rm -rf "$WORK/pkg/Living World Demo/playerdata" "$WORK/pkg/Living World Demo/stats" "$WORK/pkg/Living World Demo/advancements"
(cd "$WORK/pkg" && zip -qr "$WORK/livingworld-demo-world.zip" "Living World Demo")
echo "world zip: $WORK/livingworld-demo-world.zip"
exit $FAIL
