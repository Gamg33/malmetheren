scoreboard players add @s lwt.lvl 1
scoreboard players operation @s lwt.spent += #upcost lwt.tmp
function lwtower:tower/set_maxhp
scoreboard players operation @s lwt.hp = @s lwt.maxhp
tag @s remove lwt.off
function lwtower:tower/visual
particle minecraft:happy_villager ~ ~2 ~ 1 1.5 1 0 30
