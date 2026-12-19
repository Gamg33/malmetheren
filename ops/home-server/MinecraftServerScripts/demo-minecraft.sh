#!/bin/bash
# Switch the server between the real world and the Hall of Beginnings demo world.
#   demo-minecraft.sh on    load the separate flat world "hall_demo" with the demo datapack
#   demo-minecraft.sh off   go back to the normal world
# The two worlds are separate folders in ~/minecraft-server/data; switching never deletes either.
cd "$HOME/minecraft-server" || exit 1
ZIP=livingworld_demo_datapack.zip
FLAT='{"layers":[{"block":"minecraft:bedrock","height":1},{"block":"minecraft:stone","height":124},{"block":"minecraft:dirt","height":3},{"block":"minecraft:grass_block","height":1}],"biome":"minecraft:plains"}'

set_env() {  # set_env KEY VALUE  (writes KEY='VALUE' into .env)
  if grep -q "^$1=" .env; then sed -i "s|^$1=.*|$1='$2'|" .env; else echo "$1='$2'" >> .env; fi
}

case "$1" in
  on)
    [ -f "datapacks/$ZIP" ] || { echo "Put $ZIP in ~/minecraft-server/datapacks/ first."; exit 1; }
    python3 -m zipfile -l "datapacks/$ZIP" 2>/dev/null | grep -q 'function/build/world.mcfunction' || {
      echo "datapacks/$ZIP is incomplete (no build/world.mcfunction), so the hall would not be built."
      echo "Regenerate it with tools/demo/build_demo_pack.py, or use the zip from the project files."; exit 1; }
    FIRST=0; [ -d data/hall_demo ] || FIRST=1
    set_env LEVEL hall_demo
    set_env LEVEL_TYPE minecraft:flat
    set_env GENERATOR_SETTINGS "$FLAT"
    set_env DATAPACKS "/datapacks/$ZIP"
    docker compose down && docker compose up -d || exit 1
    if [ "$FIRST" = 1 ]; then
      echo "Waiting for the server to finish starting (can take several minutes)..."
      for _ in $(seq 1 120); do
        docker logs minecraft-server 2>&1 | grep -q 'Done (' && break; sleep 5
      done
      docker exec minecraft-server rcon-cli function lwdemo:setup
      for _ in $(seq 1 24); do
        docker logs minecraft-server 2>&1 | grep -q 'setup: build complete' && { echo "Hall of Beginnings built."; break; }
        sleep 5
      done
    fi
    echo "Demo world is live. Join the server; you arrive in the hall." ;;
  off)
    set_env LEVEL world
    set_env LEVEL_TYPE minecraft:normal
    set_env GENERATOR_SETTINGS ""
    set_env DATAPACKS ""
    docker compose down && docker compose up -d && echo "Back on the normal world." ;;
  *) echo "usage: $0 on|off"; exit 2 ;;
esac
