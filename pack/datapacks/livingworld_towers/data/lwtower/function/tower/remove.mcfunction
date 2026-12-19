scoreboard players operation #id lwt.tmp = @s lwt.id
execute as @e[tag=lwt.part,distance=..8] if score @s lwt.id = #id lwt.tmp run kill @s
fill ~-1 ~ ~-1 ~1 ~5 ~1 minecraft:air
particle minecraft:poof ~ ~1 ~ 1 1 1 0.02 30
tag @e[type=minecraft:marker,tag=lwt.padlike,distance=..0.75] remove lwt.occupied
kill @s
scoreboard players remove #towers lwt.data 1
