# One-time setup on a normal (non-flat) world: carves a level plateau at x -48..47, z -144..47,
# floor at y=64, then builds the hall on it. Players spawn in the hall and walk out into the world.
# Destructive for that area only: everything above the floor there is removed. Run once on a fresh world.
gamerule commandModificationBlockLimit 100000
gamerule spawnRadius 0
forceload add -48 -144 47 47
setworldspawn 0 65 26 180
scoreboard players set #terrain lwd.data 1
scoreboard players set #tries lwd.tmp 0
schedule function lwdemo:setup_wait 20t replace
say [lwdemo] setup: settlement mode, waiting for the build area to load
