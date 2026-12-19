# As the tower marker: (re)draw blocks, head and label for its type and level.
scoreboard players operation #id lwt.tmp = @s lwt.id
execute as @e[tag=lwt.part,distance=..8] if score @s lwt.id = #id lwt.tmp run kill @s
fill ~-1 ~ ~-1 ~1 ~5 ~1 minecraft:air
execute if score @s lwt.type matches 1 if score @s lwt.lvl matches 1 run function lwtower:visual/ballista_1
execute if score @s lwt.type matches 1 if score @s lwt.lvl matches 2 run function lwtower:visual/ballista_2
execute if score @s lwt.type matches 1 if score @s lwt.lvl matches 3 run function lwtower:visual/ballista_3
execute if score @s lwt.type matches 2 if score @s lwt.lvl matches 1 run function lwtower:visual/repeater_1
execute if score @s lwt.type matches 2 if score @s lwt.lvl matches 2 run function lwtower:visual/repeater_2
execute if score @s lwt.type matches 2 if score @s lwt.lvl matches 3 run function lwtower:visual/repeater_3
execute if score @s lwt.type matches 3 if score @s lwt.lvl matches 1 run function lwtower:visual/obelisk_1
execute if score @s lwt.type matches 3 if score @s lwt.lvl matches 2 run function lwtower:visual/obelisk_2
execute if score @s lwt.type matches 3 if score @s lwt.lvl matches 3 run function lwtower:visual/obelisk_3
execute if score @s lwt.type matches 4 if score @s lwt.lvl matches 1 run function lwtower:visual/flak_1
execute if score @s lwt.type matches 4 if score @s lwt.lvl matches 2 run function lwtower:visual/flak_2
execute if score @s lwt.type matches 4 if score @s lwt.lvl matches 3 run function lwtower:visual/flak_3
execute if score @s lwt.type matches 5 if score @s lwt.lvl matches 1 run function lwtower:visual/pylon_1
execute if score @s lwt.type matches 5 if score @s lwt.lvl matches 2 run function lwtower:visual/pylon_2
execute if score @s lwt.type matches 5 if score @s lwt.lvl matches 3 run function lwtower:visual/pylon_3
execute if score @s lwt.type matches 6 if score @s lwt.lvl matches 1 run function lwtower:visual/watchtower_1
execute if score @s lwt.type matches 6 if score @s lwt.lvl matches 2 run function lwtower:visual/watchtower_2
execute if score @s lwt.type matches 6 if score @s lwt.lvl matches 3 run function lwtower:visual/watchtower_3
execute if score @s lwt.type matches 7 if score @s lwt.lvl matches 1 run function lwtower:visual/cannon_1
execute if score @s lwt.type matches 7 if score @s lwt.lvl matches 2 run function lwtower:visual/cannon_2
execute if score @s lwt.type matches 7 if score @s lwt.lvl matches 3 run function lwtower:visual/cannon_3
execute as @e[tag=lwt.newpart] run scoreboard players operation @s lwt.id = #id lwt.tmp
tag @e[tag=lwt.newpart] remove lwt.newpart
