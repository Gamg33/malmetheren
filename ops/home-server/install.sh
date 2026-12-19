#!/bin/bash
# Installs the Living World Minecraft server on archie-A6, following the same layout as the other game servers:
#   ~/minecraft-server/          docker-compose.yml, .env, data/ (bind mount), datapacks/
#   ~/MinecraftServerScripts/    start-, stop-, update-minecraft.sh, check-status.sh (+ backup, console, demo)
#   ~/Desktop/                   Start / Stop / Update / Status launchers
# Safe to run again: it never overwrites an existing .env or touches existing worlds.
#   bash install.sh [source-dir]     (source-dir defaults to the folder this script is in)
set -euo pipefail
SRC="${1:-$(cd "$(dirname "$0")" && pwd)}"
SERVER_DIR="$HOME/minecraft-server"
SCRIPTS_DIR="$HOME/MinecraftServerScripts"
DESKTOP_DIR="$(xdg-user-dir DESKTOP 2>/dev/null || echo "$HOME/Desktop")"
CONTAINER_UID=1000   # itzg/minecraft-server runs as uid/gid 1000 by default

say() { printf '\n== %s\n' "$*"; }
set_env() { if grep -q "^$1=" "$SERVER_DIR/.env"; then sed -i "s|^$1=.*|$1=$2|" "$SERVER_DIR/.env"; else echo "$1=$2" >> "$SERVER_DIR/.env"; fi; }
get_env() { sed -n "s/^$1=//p" "$SERVER_DIR/.env" | tr -d "'\""; }

say "Checking Docker"
docker compose version >/dev/null 2>&1 || { echo "docker compose (v2) not found."; exit 1; }

say "Server folder $SERVER_DIR"
mkdir -p "$SERVER_DIR/data" "$SERVER_DIR/datapacks"
if [ -f "$SERVER_DIR/docker-compose.yml" ] && ! cmp -s "$SRC/minecraft-server/docker-compose.yml" "$SERVER_DIR/docker-compose.yml"; then
  cp "$SERVER_DIR/docker-compose.yml" "$SERVER_DIR/docker-compose.yml.bak.$(date +%Y%m%d-%H%M%S)"
  echo "old docker-compose.yml kept as a .bak copy"
fi
cp "$SRC/minecraft-server/docker-compose.yml" "$SERVER_DIR/"
if [ -f "$SERVER_DIR/.env" ]; then
  echo ".env already exists, keeping your settings"
else
  cp "$SRC/minecraft-server/env.template" "$SERVER_DIR/.env"; echo "wrote .env"
fi
if [ -f "$SRC/datapacks/livingworld_demo_datapack.zip" ]; then
  cp "$SRC/datapacks/livingworld_demo_datapack.zip" "$SERVER_DIR/datapacks/"
  echo "Hall of Beginnings demo datapack copied to datapacks/ (turn it on with demo-minecraft.sh on)"
fi

if [ "$(get_env EULA)" != "TRUE" ] && [ -t 0 ]; then
  say "Minecraft EULA"
  echo "The server only starts once you accept the Minecraft EULA: https://aka.ms/MinecraftEULA"
  read -r -p "Do you accept it? [y/N] " a
  case "$a" in [yY]*) set_env EULA TRUE ;; *) echo "Left EULA=FALSE in .env; set it to TRUE yourself to start." ;; esac
fi
if [ -z "$(get_env OPS)" ] && [ -t 0 ]; then
  read -r -p "Your Minecraft username (made op and whitelisted; Enter to skip): " me
  if [ -n "$me" ]; then
    set_env OPS "$me"
    if [ -z "$(get_env WHITELIST)" ]; then set_env WHITELIST "$me"; fi
  fi
fi

say "Giving the data folder to the container user ($CONTAINER_UID:$CONTAINER_UID), needs sudo"
sudo chown -R "$CONTAINER_UID:$CONTAINER_UID" "$SERVER_DIR/data"

say "Scripts in $SCRIPTS_DIR"
mkdir -p "$SCRIPTS_DIR"
cp "$SRC"/MinecraftServerScripts/*.sh "$SCRIPTS_DIR/"
chmod +x "$SCRIPTS_DIR"/*.sh
ls -1 "$SCRIPTS_DIR"

say "Desktop launchers in $DESKTOP_DIR"
mkdir -p "$DESKTOP_DIR"
for f in "$SRC"/Desktop/*.desktop; do
  cp "$f" "$DESKTOP_DIR/"; chmod +x "$DESKTOP_DIR/$(basename "$f")"
  gio set "$DESKTOP_DIR/$(basename "$f")" metadata::trusted true 2>/dev/null || true
done
ls -1 "$DESKTOP_DIR"/*Minecraft*.desktop

say "Pulling the server image"
(cd "$SERVER_DIR" && docker compose pull)

say "Done"
cat <<MSG
Router: forward TCP 25565 -> 192.168.129.6:25565 (alias Minecraft).
Friends: add each one with  $SCRIPTS_DIR/console-minecraft.sh whitelist add <name>
Start:   $SCRIPTS_DIR/start-minecraft.sh  (or the Start Minecraft launcher). First start takes 5-10 minutes.
MSG
if [ "$(get_env EULA)" = "TRUE" ] && [ -t 0 ]; then
  read -r -p "Start the server now? [Y/n] " a
  case "$a" in [nN]*) ;; *) "$SCRIPTS_DIR/start-minecraft.sh" ;; esac
fi
