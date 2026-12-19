#!/bin/bash
# Stop, back up the worlds, pull the newest server image, start. Mods re-sync from the pack on start.
cd "$HOME/minecraft-server" || exit 1
docker compose down
"$HOME"/MinecraftServerScripts/backup-minecraft.sh || { echo "Backup failed, not updating. Start again with start-minecraft.sh"; exit 1; }
docker compose pull
docker compose up -d
