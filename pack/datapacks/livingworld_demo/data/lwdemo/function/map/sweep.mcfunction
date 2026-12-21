# Belt and braces on top of the lighting: no hostile mob may stand in or on the hall. Removed without loot.
execute as @e[type=#lwdemo:hostile,x=-19,y=-64,z=-34,dx=38,dy=400,dz=67] at @s run tp @s ~ -200 ~
# Settlement safe zone (#safe 1): the whole plateau, except mobs our own trials, ambushes and towers summon.
execute if score #safe lwd.data matches 1 as @e[type=#lwdemo:hostile,x=-48,y=-64,z=-144,dx=96,dy=400,dz=192,tag=!lwd.siege,tag=!lwd.ambusher,tag=!lwt.foe] at @s run function lwdemo:map/void
