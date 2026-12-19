#!/bin/bash
cd "$HOME/minecraft-server" || exit 1
docker compose ps
echo
docker logs --tail=30 minecraft-server
