scoreboard players set #fail lwd.tmp 0
execute if block 0 66 0 minecraft:white_banner run say [lwdemo-selftest] PASS banner on pedestal
execute unless block 0 66 0 minecraft:white_banner run say [lwdemo-selftest] FAIL banner on pedestal
execute unless block 0 66 0 minecraft:white_banner run scoreboard players add #fail lwd.tmp 1
execute if block 0 65 1 minecraft:dark_oak_wall_sign run say [lwdemo-selftest] PASS raise-banner sign
execute unless block 0 65 1 minecraft:dark_oak_wall_sign run say [lwdemo-selftest] FAIL raise-banner sign
execute unless block 0 65 1 minecraft:dark_oak_wall_sign run scoreboard players add #fail lwd.tmp 1
execute if block 0 65 -110 minecraft:chiseled_polished_blackstone run say [lwdemo-selftest] PASS Threshold altar
execute unless block 0 65 -110 minecraft:chiseled_polished_blackstone run say [lwdemo-selftest] FAIL Threshold altar
execute unless block 0 65 -110 minecraft:chiseled_polished_blackstone run scoreboard players add #fail lwd.tmp 1
execute if block 0 65 -109 minecraft:dark_oak_wall_sign run say [lwdemo-selftest] PASS trial sign
execute unless block 0 65 -109 minecraft:dark_oak_wall_sign run say [lwdemo-selftest] FAIL trial sign
execute unless block 0 65 -109 minecraft:dark_oak_wall_sign run scoreboard players add #fail lwd.tmp 1
execute if block -13 65 -12 minecraft:spruce_wall_sign run say [lwdemo-selftest] PASS west class shrine sign
execute unless block -13 65 -12 minecraft:spruce_wall_sign run say [lwdemo-selftest] FAIL west class shrine sign
execute unless block -13 65 -12 minecraft:spruce_wall_sign run scoreboard players add #fail lwd.tmp 1
execute if block 13 65 13 minecraft:spruce_wall_sign run say [lwdemo-selftest] PASS east class shrine sign
execute unless block 13 65 13 minecraft:spruce_wall_sign run say [lwdemo-selftest] FAIL east class shrine sign
execute unless block 13 65 13 minecraft:spruce_wall_sign run scoreboard players add #fail lwd.tmp 1
execute if block -12 65 -21 minecraft:spruce_wall_sign run say [lwdemo-selftest] PASS armory sign
execute unless block -12 65 -21 minecraft:spruce_wall_sign run say [lwdemo-selftest] FAIL armory sign
execute unless block -12 65 -21 minecraft:spruce_wall_sign run scoreboard players add #fail lwd.tmp 1
execute if block 12 65 -21 minecraft:spruce_wall_sign run say [lwdemo-selftest] PASS exchange sign
execute unless block 12 65 -21 minecraft:spruce_wall_sign run say [lwdemo-selftest] FAIL exchange sign
execute unless block 12 65 -21 minecraft:spruce_wall_sign run scoreboard players add #fail lwd.tmp 1
execute if block -20 65 -45 minecraft:wheat[age=7] run say [lwdemo-selftest] PASS wheat field
execute unless block -20 65 -45 minecraft:wheat[age=7] run say [lwdemo-selftest] FAIL wheat field
execute unless block -20 65 -45 minecraft:wheat[age=7] run scoreboard players add #fail lwd.tmp 1
execute if entity @e[type=minecraft:armor_stand,tag=lwd.deco] run say [lwdemo-selftest] PASS class display stands
execute unless entity @e[type=minecraft:armor_stand,tag=lwd.deco] run say [lwdemo-selftest] FAIL class display stands
execute unless entity @e[type=minecraft:armor_stand,tag=lwd.deco] run scoreboard players add #fail lwd.tmp 1
execute if entity @e[type=minecraft:text_display,tag=lwd.deco] run say [lwdemo-selftest] PASS floating labels
execute unless entity @e[type=minecraft:text_display,tag=lwd.deco] run say [lwdemo-selftest] FAIL floating labels
execute unless entity @e[type=minecraft:text_display,tag=lwd.deco] run scoreboard players add #fail lwd.tmp 1
execute if entity @e[type=minecraft:marker,tag=lwd.pad.6] run say [lwdemo-selftest] PASS tower pad 6 marker
execute unless entity @e[type=minecraft:marker,tag=lwd.pad.6] run say [lwdemo-selftest] FAIL tower pad 6 marker
execute unless entity @e[type=minecraft:marker,tag=lwd.pad.6] run scoreboard players add #fail lwd.tmp 1
execute if block -10 70 -114 minecraft:air run say [lwdemo-selftest] PASS tower pad 1 headroom clear
execute unless block -10 70 -114 minecraft:air run say [lwdemo-selftest] FAIL tower pad 1 headroom clear
execute unless block -10 70 -114 minecraft:air run scoreboard players add #fail lwd.tmp 1
execute if block 0 95 0 minecraft:deepslate_tile_slab run say [lwdemo-selftest] PASS roof ridge
execute unless block 0 95 0 minecraft:deepslate_tile_slab run say [lwdemo-selftest] FAIL roof ridge
execute unless block 0 95 0 minecraft:deepslate_tile_slab run scoreboard players add #fail lwd.tmp 1
execute if score #version lwd.data matches 1.. run say [lwdemo-selftest] PASS data version record
execute unless score #version lwd.data matches 1.. run say [lwdemo-selftest] FAIL data version record
execute unless score #version lwd.data matches 1.. run scoreboard players add #fail lwd.tmp 1
execute if score #built lwd.data matches 1 run say [lwdemo-selftest] PASS built flag
execute unless score #built lwd.data matches 1 run say [lwdemo-selftest] FAIL built flag
execute unless score #built lwd.data matches 1 run scoreboard players add #fail lwd.tmp 1
execute if block -40 200 -140 minecraft:air run say [lwdemo-selftest] PASS open sky over the settlement
execute unless block -40 200 -140 minecraft:air run say [lwdemo-selftest] FAIL open sky over the settlement
execute unless block -40 200 -140 minecraft:air run scoreboard players add #fail lwd.tmp 1
execute if block 40 62 40 minecraft:dirt run say [lwdemo-selftest] PASS solid ground under the settlement
execute unless block 40 62 40 minecraft:dirt run say [lwdemo-selftest] FAIL solid ground under the settlement
execute unless block 40 62 40 minecraft:dirt run scoreboard players add #fail lwd.tmp 1
execute store result score #n lwd.tmp if entity @e[type=minecraft:armor_stand,tag=lwd.deco]
execute if score #n lwd.tmp matches 12 run say [lwdemo-selftest] PASS 12 class stands
execute unless score #n lwd.tmp matches 12 run say [lwdemo-selftest] FAIL expected 12 class stands
execute unless score #n lwd.tmp matches 12 run scoreboard players add #fail lwd.tmp 1
scoreboard players set #n lwd.tmp 0
execute as @e[type=minecraft:armor_stand,tag=lwd.shrine] if data entity @s HandItems[0].id run scoreboard players add #n lwd.tmp 1
execute if score #n lwd.tmp matches 12 run say [lwdemo-selftest] PASS 12 shrine stands show main-hand item
execute unless score #n lwd.tmp matches 12 run say [lwdemo-selftest] FAIL shrine stands missing main-hand item
execute unless score #n lwd.tmp matches 12 run scoreboard players add #fail lwd.tmp 1
scoreboard players set #n lwd.tmp 0
execute as @e[type=minecraft:armor_stand,tag=lwd.shrine] if data entity @s ArmorItems[2].id run scoreboard players add #n lwd.tmp 1
execute if score #n lwd.tmp matches 12 run say [lwdemo-selftest] PASS 12 shrine stands show chest armour
execute unless score #n lwd.tmp matches 12 run say [lwdemo-selftest] FAIL shrine stands missing chest armour
execute unless score #n lwd.tmp matches 12 run scoreboard players add #fail lwd.tmp 1
scoreboard players set #n lwd.tmp 0
execute positioned -14 66 -12 if entity @e[type=minecraft:armor_stand,tag=lwd.shrine,dx=0,dy=0,dz=0] run scoreboard players add #n lwd.tmp 1
execute positioned -14 66 -7 if entity @e[type=minecraft:armor_stand,tag=lwd.shrine,dx=0,dy=0,dz=0] run scoreboard players add #n lwd.tmp 1
execute positioned -14 66 -2 if entity @e[type=minecraft:armor_stand,tag=lwd.shrine,dx=0,dy=0,dz=0] run scoreboard players add #n lwd.tmp 1
execute positioned -14 66 3 if entity @e[type=minecraft:armor_stand,tag=lwd.shrine,dx=0,dy=0,dz=0] run scoreboard players add #n lwd.tmp 1
execute positioned -14 66 8 if entity @e[type=minecraft:armor_stand,tag=lwd.shrine,dx=0,dy=0,dz=0] run scoreboard players add #n lwd.tmp 1
execute positioned -14 66 13 if entity @e[type=minecraft:armor_stand,tag=lwd.shrine,dx=0,dy=0,dz=0] run scoreboard players add #n lwd.tmp 1
execute positioned 14 66 -12 if entity @e[type=minecraft:armor_stand,tag=lwd.shrine,dx=0,dy=0,dz=0] run scoreboard players add #n lwd.tmp 1
execute positioned 14 66 -7 if entity @e[type=minecraft:armor_stand,tag=lwd.shrine,dx=0,dy=0,dz=0] run scoreboard players add #n lwd.tmp 1
execute positioned 14 66 -2 if entity @e[type=minecraft:armor_stand,tag=lwd.shrine,dx=0,dy=0,dz=0] run scoreboard players add #n lwd.tmp 1
execute positioned 14 66 3 if entity @e[type=minecraft:armor_stand,tag=lwd.shrine,dx=0,dy=0,dz=0] run scoreboard players add #n lwd.tmp 1
execute positioned 14 66 8 if entity @e[type=minecraft:armor_stand,tag=lwd.shrine,dx=0,dy=0,dz=0] run scoreboard players add #n lwd.tmp 1
execute positioned 14 66 13 if entity @e[type=minecraft:armor_stand,tag=lwd.shrine,dx=0,dy=0,dz=0] run scoreboard players add #n lwd.tmp 1
execute if score #n lwd.tmp matches 12 run say [lwdemo-selftest] PASS all 12 class displays stand on their pedestals
execute unless score #n lwd.tmp matches 12 run say [lwdemo-selftest] FAIL some class displays are off their pedestals
execute unless score #n lwd.tmp matches 12 run scoreboard players add #fail lwd.tmp 1
execute if score #fail lwd.tmp matches 0 run say [lwdemo-selftest] ALL PASS
execute unless score #fail lwd.tmp matches 0 run say [lwdemo-selftest] SOME FAILED
