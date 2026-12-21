# One-time map setup for a fresh superflat 1.21.1 world. Safe to re-run (rebuilds the map, keeps player data).
gamerule commandModificationBlockLimit 100000
gamerule keepInventory true
gamerule spawnRadius 0
gamerule doInsomnia false
gamerule doPatrolSpawning false
gamerule doTraderSpawning false
difficulty normal
forceload add -48 -144 47 47
setworldspawn 0 65 26 180
scoreboard players set #terrain lwd.data 0
scoreboard players set #tries lwd.tmp 0
schedule function lwdemo:setup_wait 20t replace
say [lwdemo] setup: waiting for the build area to load
