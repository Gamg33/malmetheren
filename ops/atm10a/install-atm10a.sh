#!/bin/bash
# Sets up All the Mods 10: Aeronautics (ATM10A) on archie-A6 as its own server in ~/atm10a-server.
# The old Living World server in ~/minecraft-server is left untouched; it is only stopped because both use port 25565.
# Also installs our Living World datapacks (Hall of Beginnings settlement, siege towers, landmark templates)
# from the datapacks/ folder next to this script. Copy the whole atm10a folder to the server:
#   scp -r atm10a archie@archie-A6:~      then      bash ~/atm10a/install-atm10a.sh
set -e
HERE="$(cd "$(dirname "$0")" && pwd)"
DIR="$HOME/atm10a-server"
SCRIPTS="$HOME/ATM10AServerScripts"
mkdir -p "$DIR/data" "$DIR/downloads" "$DIR/datapacks" "$SCRIPTS"
if ls "$HERE"/datapacks/*.zip >/dev/null 2>&1; then
  cp "$HERE"/datapacks/*.zip "$DIR/datapacks/"
  echo "Datapacks copied: $(cd "$DIR/datapacks" && ls *.zip | tr '\n' ' ')"
else
  echo "No datapacks/ folder next to this script: the server will run plain ATM10A without our settlement."
fi

# Reuse the whitelist and ops from the old server if they exist.
OLD="$HOME/minecraft-server/.env"
get_old() { [ -f "$OLD" ] || return 0; grep "^$1=" "$OLD" | head -1 | cut -d= -f2- | tr -d "'\""; }
WL="$(get_old WHITELIST)"; OPS="$(get_old OPS)"

if [ ! -f "$DIR/.env" ]; then
  read -rp "Accept the Minecraft EULA (https://aka.ms/MinecraftEULA)? [y/N] " a
  [ "$a" = y ] || [ "$a" = Y ] || { echo "EULA not accepted, stopping."; exit 1; }
  [ -n "$OPS" ] || read -rp "Your Minecraft name (op + whitelist): " OPS
  [ -n "$WL" ] || WL="$OPS"
  cat > "$DIR/.env" <<ENV
EULA=TRUE
SERVER_PORT=25565
# ATM recommends 10-12 GB. ARK shares this box; lower to 8G if memory gets tight.
MEMORY=10G
MEM_LIMIT=13g
# Which ATM10A version to run. Empty = newest on first start. After the first start, put the version you got
# here (e.g. 0.8.0) so the server never upgrades by itself. Players must install the same version.
ATM_VERSION=
OPS=$OPS
WHITELIST=$WL
MAX_PLAYERS=10
DIFFICULTY=normal
VIEW_DISTANCE=10
SIMULATION_DISTANCE=8
TZ=Etc/UTC
MOTD=Living World - ATM10 Aeronautics
ENV
fi

# Living World additions on top of the pack, downloaded by the server from CurseForge. Rewritten on every
# install so the list matches this script; players add the same mods to their ATM10A profile (docs/THEATER.md).
mkdir -p "$DIR/extras"
cat > "$DIR/extras/cf-mods.txt" <<'MODS'
# One CurseForge mod per line: slug, slug:fileId or slug@part-of-the-file-name.
# Starlight Cinema: WATERFrAMES 3 alpha (YouTube needs WATERMeDIA 3; 2.1.x dropped YouTube). Clients: same versions + WATERMeDIA: Binaries.
waterframes@3.0.0-alpha.2
watermedia@3.0.4
MODS

cat > "$DIR/docker-compose.yml" <<'YML'
# All the Mods 10: Aeronautics from CurseForge (itzg AUTO_CURSEFORGE). Settings in .env.
services:
  minecraft:
    image: itzg/minecraft-server:java21
    container_name: atm10a-server
    restart: unless-stopped
    tty: true
    stdin_open: true
    environment:
      - EULA=${EULA:-FALSE}
      - TYPE=AUTO_CURSEFORGE
      - CF_SLUG=all-the-mods-10-aeronautics
      # Pins the pack version when ATM_VERSION is set (matches the file name, e.g. ATM10AERO-0.8.0).
      - CF_FILENAME_MATCHER=${ATM_VERSION:-}
      # Extra mods on top of the pack (extras/cf-mods.txt).
      - CURSEFORGE_FILES=@/extras/cf-mods.txt
      - MEMORY=${MEMORY:-10G}
      - USE_AIKAR_FLAGS=true
      - TZ=${TZ:-Etc/UTC}
      - MOTD=${MOTD:-Living World}
      - ONLINE_MODE=true
      # Required: airship passengers get kicked for "flying" without it.
      - ALLOW_FLIGHT=true
      - ENABLE_WHITELIST=true
      - ENFORCE_WHITELIST=true
      - WHITELIST=${WHITELIST:-}
      - OPS=${OPS:-}
      - MAX_PLAYERS=${MAX_PLAYERS:-10}
      - DIFFICULTY=${DIFFICULTY:-normal}
      - VIEW_DISTANCE=${VIEW_DISTANCE:-10}
      - SIMULATION_DISTANCE=${SIMULATION_DISTANCE:-8}
      - SPAWN_PROTECTION=0
      - MAX_TICK_TIME=-1
      # Our Living World datapacks, copied into the world on every start.
      - DATAPACKS=/datapacks/livingworld_demo_datapack.zip,/datapacks/livingworld_towers_datapack.zip,/datapacks/livingworld_landmarks_datapack.zip
    ports:
      - "${SERVER_PORT:-25565}:25565"
    volumes:
      - ./data:/data
      # Mods CurseForge won't let the server download go here (the log names them if any).
      - ./downloads:/downloads
      - ./extras:/extras:ro
      - ./datapacks:/datapacks:ro
    mem_limit: ${MEM_LIMIT:-13g}
    stop_grace_period: 2m
YML

[ -f "$DIR/data/world/level.dat" ] || touch "$DIR/.fresh-world"
sudo chown -R 1000:1000 "$DIR/data" "$DIR/downloads" "$DIR/datapacks" "$DIR/extras"

cat > "$SCRIPTS/start-atm10a.sh" <<'S'
#!/bin/bash
cd "$HOME/minecraft-server" 2>/dev/null && docker compose down 2>/dev/null   # old server uses the same port
cd "$HOME/atm10a-server" || exit 1
docker compose up -d
echo "Starting. The first start downloads about 420 mods (10-20 minutes). Watch with check-atm10a.sh."
# First start of a new world: build the settlement (Hall of Beginnings) at spawn.
[ -f "$HOME/atm10a-server/.settlement-built" ] || "$HOME/ATM10AServerScripts/settlement-atm10a.sh"
S
cat > "$SCRIPTS/settlement-atm10a.sh" <<'S'
#!/bin/bash
# Builds our settlement (the Hall of Beginnings) at the world spawn, once per world.
# It flattens x -48..47, z -144..47 to a plateau at y=64 and builds the hall, road, fields and Threshold on it.
# Players then spawn in the hall and walk out into the ATM10A world.
cd "$HOME/atm10a-server" || exit 1
MARK=.settlement-built
if [ -f "$MARK" ] && [ "$1" != "--again" ]; then echo "Settlement already built ($(cat $MARK)). Use --again to rebuild it."; exit 0; fi
if [ -f data/world/level.dat ] && [ ! -f .fresh-world ]; then
  echo "This world already exists. Building the settlement flattens everything at x -48..47, z -144..47 (around 0,0)."
  read -rp "Build it here anyway? [y/N] " a; [ "$a" = y ] || [ "$a" = Y ] || { echo "Skipped. Run settlement-atm10a.sh later."; exit 0; }
fi
echo "Waiting for the server to finish starting (the first ATM10A start can take 20 minutes)..."
for _ in $(seq 1 360); do docker logs atm10a-server 2>&1 | grep -q 'Done (' && break; sleep 5; done
docker logs atm10a-server 2>&1 | grep -q 'Done (' || { echo "Server did not start in 30 minutes; run settlement-atm10a.sh again later."; exit 1; }
docker exec atm10a-server rcon-cli datapack list enabled
docker exec atm10a-server rcon-cli function lwdemo:setup_settlement
echo "Building (about a minute)..."
for _ in $(seq 1 60); do
  if docker logs --since 10m atm10a-server 2>&1 | grep -q 'setup: build complete'; then
    docker exec atm10a-server rcon-cli function lwdemo:test/selftest
    sleep 2; docker logs --since 1m atm10a-server 2>&1 | grep 'lwdemo-selftest' | tail -3
    date "+%Y-%m-%d %H:%M" > "$MARK"; rm -f .fresh-world; echo "Settlement built. New players arrive in the Hall of Beginnings."; exit 0
  fi
  docker logs --since 10m atm10a-server 2>&1 | grep -q 'SETUP FAILED' && break
  sleep 5
done
echo "The settlement build did not finish. Check with check-atm10a.sh; the log lines start with [lwdemo]."; exit 1
S
cat > "$SCRIPTS/stop-atm10a.sh" <<'S'
#!/bin/bash
cd "$HOME/atm10a-server" || exit 1
docker compose down
S
cat > "$SCRIPTS/check-atm10a.sh" <<'S'
#!/bin/bash
cd "$HOME/atm10a-server" || exit 1
docker compose ps
echo
docker logs --tail=30 atm10a-server
S
cat > "$SCRIPTS/console-atm10a.sh" <<'S'
#!/bin/bash
# e.g.  console-atm10a.sh whitelist add FriendName   (no arguments = interactive console)
docker exec -i atm10a-server rcon-cli "$@"
S
cat > "$SCRIPTS/backup-atm10a.sh" <<'S'
#!/bin/bash
# Backs up worlds and configs to ~/atm10a-backups (newest 10 kept). Stop the server first.
cd "$HOME/atm10a-server" || exit 1
if [ -n "$(docker compose ps -q --status running 2>/dev/null)" ]; then echo "Stop the server first."; exit 1; fi
mkdir -p "$HOME/atm10a-backups"
OUT="$HOME/atm10a-backups/atm10a-$(date +%Y%m%d-%H%M%S).tar.gz"
sudo tar czf "$OUT" --exclude=data/libraries --exclude=data/mods --exclude=data/.cache --exclude=data/logs \
  --exclude='data/*.jar' data .env docker-compose.yml || exit 1
sudo chown "$(id -u):$(id -g)" "$OUT"
echo "Backup written: $OUT ($(du -h "$OUT" | cut -f1))"
ls -1t "$HOME"/atm10a-backups/atm10a-*.tar.gz | tail -n +11 | xargs -r rm -f
S
chmod +x "$SCRIPTS"/*.sh

for n in Start Stop Status; do
  case $n in Start) s=start-atm10a.sh;; Stop) s=stop-atm10a.sh;; Status) s=check-atm10a.sh;; esac
  cat > "$HOME/Desktop/$n-ATM10A.desktop" <<D
[Desktop Entry]
Type=Application
Name=$n ATM10A
Exec=gnome-terminal -- bash -c "$SCRIPTS/$s; exec bash"
Icon=utilities-terminal
Terminal=false
D
  chmod +x "$HOME/Desktop/$n-ATM10A.desktop"
done

docker compose -f "$DIR/docker-compose.yml" pull
echo
echo "Installed in $DIR. Start it with:  $SCRIPTS/start-atm10a.sh"
