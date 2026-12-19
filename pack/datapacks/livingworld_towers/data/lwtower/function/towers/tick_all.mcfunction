# Only entities the siege system tagged can ever be targeted: no players, villagers or pets.
tag @e[tag=lwt.target] remove lwt.target
tag @e[tag=lwd.siege,type=!minecraft:player] add lwt.target
tag @e[tag=lwt.foe,type=!minecraft:player] add lwt.target
execute as @e[type=minecraft:marker,tag=lwt.tower,tag=!lwt.off] at @s run function lwtower:tower/tick
