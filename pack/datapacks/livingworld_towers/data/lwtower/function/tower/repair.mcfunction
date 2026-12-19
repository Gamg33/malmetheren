scoreboard players add @s lwt.hp 10
execute if score @s lwt.hp > @s lwt.maxhp run scoreboard players operation @s lwt.hp = @s lwt.maxhp
tag @s remove lwt.off
particle minecraft:wax_off ~ ~1.5 ~ 0.6 0.8 0.6 0 15
