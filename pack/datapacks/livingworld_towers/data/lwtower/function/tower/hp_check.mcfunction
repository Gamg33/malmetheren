execute if entity @s[tag=lwt.off] run return run particle minecraft:large_smoke ~ ~2 ~ 0.3 0.6 0.3 0.01 6
execute store result score #n lwt.tmp if entity @e[tag=lwt.target,distance=..2.4]
execute if score #n lwt.tmp matches 0 run return 0
scoreboard players operation @s lwt.hp -= #n lwt.tmp
particle minecraft:block{block_state:{Name:"minecraft:stone_bricks"}} ~ ~1 ~ 0.5 0.5 0.5 0 8
execute if score @s lwt.hp matches ..0 run function lwtower:tower/disable
