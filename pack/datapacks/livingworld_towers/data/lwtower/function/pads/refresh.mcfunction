# Any lwd.pad (demo map) or lwt.pad (test range) marker is a build pad. Occupancy is recomputed from
# the towers themselves, so a map rebuild that re-summons pads can never strand or double-book a pad.
tag @e[type=minecraft:marker,tag=lwd.pad] add lwt.padlike
tag @e[type=minecraft:marker,tag=lwt.pad] add lwt.padlike
tag @e[type=minecraft:marker,tag=lwt.padlike] remove lwt.occupied
execute as @e[type=minecraft:marker,tag=lwt.tower] at @s run tag @e[type=minecraft:marker,tag=lwt.padlike,distance=..0.75] add lwt.occupied
execute store result score #towers lwt.data if entity @e[type=minecraft:marker,tag=lwt.tower]
