#!/bin/bash
# Back up worlds, configs, whitelist and ops to ~/minecraft-backups (keeps the newest 10).
# Mods and libraries are left out: they are re-downloaded from the pack.
# Run it while the server is stopped (update-minecraft.sh does that for you).
cd "$HOME/minecraft-server" || exit 1
if [ -n "$(docker compose ps -q --status running 2>/dev/null)" ]; then
  echo "The server is running. Stop it first (stop-minecraft.sh) so the backup is consistent."; exit 1
fi
mkdir -p "$HOME/minecraft-backups"
OUT="$HOME/minecraft-backups/minecraft-$(date +%Y%m%d-%H%M%S).tar.gz"
sudo tar czf "$OUT" --exclude=data/libraries --exclude=data/mods --exclude=data/.cache --exclude=data/logs \
  --exclude='data/*.jar' data .env docker-compose.yml || exit 1
sudo chown "$(id -u):$(id -g)" "$OUT"
echo "Backup written: $OUT ($(du -h "$OUT" | cut -f1))"
ls -1t "$HOME"/minecraft-backups/minecraft-*.tar.gz | tail -n +11 | xargs -r rm -f
