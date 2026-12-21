kill @e[type=minecraft:item,x=-48,y=-64,z=-144,dx=96,dy=400,dz=192]
execute as @e[type=#lwdemo:hostile,x=-48,y=-64,z=-144,dx=96,dy=400,dz=192] run tp @s ~ -200 ~
execute if score #terrain lwd.data matches 1 run scoreboard players set #settle lwd.tmp 1
scoreboard players set #terrain lwd.data 0
scoreboard players set #built lwd.data 0
function lwdemo:map/world
execute unless score #built lwd.data matches 1 run say [lwdemo] SETUP FAILED: lwdemo:map/world did not run. The datapack is incomplete; rebuild it with tools/demo/build_demo_pack.py.
execute unless score #built lwd.data matches 1 run return fail
function lwdemo:flag/reset
time set day
execute if score #settle lwd.tmp matches 1 run function lwdemo:map/safezone
scoreboard players set #settle lwd.tmp 0
forceload remove -48 -144 47 47
forceload add -16 -128 15 15
say [lwdemo] setup: build complete
