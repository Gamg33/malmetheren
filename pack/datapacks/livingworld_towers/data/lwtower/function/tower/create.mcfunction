# As the pad marker. #type, #owner and #price are set by the caller.
tag @s add lwt.occupied
scoreboard players add #nextid lwt.data 1
summon minecraft:marker ~ ~ ~ {Tags:["lwt.tower","lwt.new"]}
execute if entity @s[tag=lwt.free] run tag @e[type=minecraft:marker,tag=lwt.new] add lwt.free
execute as @e[type=minecraft:marker,tag=lwt.new] at @s run function lwtower:tower/init
scoreboard players add #towers lwt.data 1
