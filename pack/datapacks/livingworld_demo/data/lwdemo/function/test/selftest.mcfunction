scoreboard players set #fail lwd.tmp 0
execute if block 0 -59 0 minecraft:white_banner run say [lwdemo-selftest] PASS banner on pedestal
execute unless block 0 -59 0 minecraft:white_banner run say [lwdemo-selftest] FAIL banner on pedestal
execute unless block 0 -59 0 minecraft:white_banner run scoreboard players add #fail lwd.tmp 1
execute if block 0 -60 1 minecraft:dark_oak_wall_sign run say [lwdemo-selftest] PASS raise-banner sign
execute unless block 0 -60 1 minecraft:dark_oak_wall_sign run say [lwdemo-selftest] FAIL raise-banner sign
execute unless block 0 -60 1 minecraft:dark_oak_wall_sign run scoreboard players add #fail lwd.tmp 1
execute if block 0 -60 -110 minecraft:chiseled_polished_blackstone run say [lwdemo-selftest] PASS Threshold altar
execute unless block 0 -60 -110 minecraft:chiseled_polished_blackstone run say [lwdemo-selftest] FAIL Threshold altar
execute unless block 0 -60 -110 minecraft:chiseled_polished_blackstone run scoreboard players add #fail lwd.tmp 1
execute if block 0 -60 -109 minecraft:dark_oak_wall_sign run say [lwdemo-selftest] PASS trial sign
execute unless block 0 -60 -109 minecraft:dark_oak_wall_sign run say [lwdemo-selftest] FAIL trial sign
execute unless block 0 -60 -109 minecraft:dark_oak_wall_sign run scoreboard players add #fail lwd.tmp 1
execute if block -13 -60 -12 minecraft:spruce_wall_sign run say [lwdemo-selftest] PASS west class shrine sign
execute unless block -13 -60 -12 minecraft:spruce_wall_sign run say [lwdemo-selftest] FAIL west class shrine sign
execute unless block -13 -60 -12 minecraft:spruce_wall_sign run scoreboard players add #fail lwd.tmp 1
execute if block 13 -60 13 minecraft:spruce_wall_sign run say [lwdemo-selftest] PASS east class shrine sign
execute unless block 13 -60 13 minecraft:spruce_wall_sign run say [lwdemo-selftest] FAIL east class shrine sign
execute unless block 13 -60 13 minecraft:spruce_wall_sign run scoreboard players add #fail lwd.tmp 1
execute if block -12 -60 -21 minecraft:spruce_wall_sign run say [lwdemo-selftest] PASS armory sign
execute unless block -12 -60 -21 minecraft:spruce_wall_sign run say [lwdemo-selftest] FAIL armory sign
execute unless block -12 -60 -21 minecraft:spruce_wall_sign run scoreboard players add #fail lwd.tmp 1
execute if block 12 -60 -21 minecraft:spruce_wall_sign run say [lwdemo-selftest] PASS exchange sign
execute unless block 12 -60 -21 minecraft:spruce_wall_sign run say [lwdemo-selftest] FAIL exchange sign
execute unless block 12 -60 -21 minecraft:spruce_wall_sign run scoreboard players add #fail lwd.tmp 1
execute if block -20 -60 -45 minecraft:wheat[age=7] run say [lwdemo-selftest] PASS wheat field
execute unless block -20 -60 -45 minecraft:wheat[age=7] run say [lwdemo-selftest] FAIL wheat field
execute unless block -20 -60 -45 minecraft:wheat[age=7] run scoreboard players add #fail lwd.tmp 1
execute if entity @e[type=minecraft:armor_stand,tag=lwd.deco] run say [lwdemo-selftest] PASS class display stands
execute unless entity @e[type=minecraft:armor_stand,tag=lwd.deco] run say [lwdemo-selftest] FAIL class display stands
execute unless entity @e[type=minecraft:armor_stand,tag=lwd.deco] run scoreboard players add #fail lwd.tmp 1
execute if entity @e[type=minecraft:text_display,tag=lwd.deco] run say [lwdemo-selftest] PASS floating labels
execute unless entity @e[type=minecraft:text_display,tag=lwd.deco] run say [lwdemo-selftest] FAIL floating labels
execute unless entity @e[type=minecraft:text_display,tag=lwd.deco] run scoreboard players add #fail lwd.tmp 1
execute if score #version lwd.data matches 1.. run say [lwdemo-selftest] PASS data version record
execute unless score #version lwd.data matches 1.. run say [lwdemo-selftest] FAIL data version record
execute unless score #version lwd.data matches 1.. run scoreboard players add #fail lwd.tmp 1
execute if score #built lwd.data matches 1 run say [lwdemo-selftest] PASS built flag
execute unless score #built lwd.data matches 1 run say [lwdemo-selftest] FAIL built flag
execute unless score #built lwd.data matches 1 run scoreboard players add #fail lwd.tmp 1
execute store result score #n lwd.tmp if entity @e[type=minecraft:armor_stand,tag=lwd.deco]
execute if score #n lwd.tmp matches 12 run say [lwdemo-selftest] PASS 12 class stands
execute unless score #n lwd.tmp matches 12 run say [lwdemo-selftest] FAIL expected 12 class stands
execute unless score #n lwd.tmp matches 12 run scoreboard players add #fail lwd.tmp 1
execute if score #fail lwd.tmp matches 0 run say [lwdemo-selftest] ALL PASS
execute unless score #fail lwd.tmp matches 0 run say [lwdemo-selftest] SOME FAILED
