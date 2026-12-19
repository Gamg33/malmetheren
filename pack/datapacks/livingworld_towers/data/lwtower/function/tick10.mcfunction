execute as @a[gamemode=!spectator] at @s run function lwtower:ui/player
execute as @e[type=minecraft:item_display,tag=lwt.spin] at @s run tp @s ~ ~ ~ ~12 ~
execute as @e[type=minecraft:marker,tag=lwt.trap] at @s run function lwtower:trap/tick
