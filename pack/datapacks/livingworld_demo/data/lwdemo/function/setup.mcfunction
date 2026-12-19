# One-time map setup for a fresh superflat 1.21.1 world. Safe to re-run (rebuilds the map, keeps player data).
gamerule commandModificationBlockLimit 100000
gamerule keepInventory true
gamerule spawnRadius 0
gamerule doInsomnia false
gamerule doPatrolSpawning false
gamerule doTraderSpawning false
difficulty normal
forceload add -48 -144 47 47
setworldspawn 0 -60 26 180
schedule function lwdemo:setup_2 40t replace
say [lwdemo] setup: chunks loading, building in 2 seconds
