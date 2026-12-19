#!/bin/bash
# Run a server command, e.g.:  console-minecraft.sh whitelist add FriendName
# With no arguments it opens an interactive console (type "exit" to leave it; the server keeps running).
docker exec -i minecraft-server rcon-cli "$@"
