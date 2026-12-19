#!/bin/bash
cd "$HOME/minecraft-server" || exit 1
docker compose up -d
echo "Starting. The first start downloads NeoForge and every mod (5-10 minutes); watch it with check-status.sh."
