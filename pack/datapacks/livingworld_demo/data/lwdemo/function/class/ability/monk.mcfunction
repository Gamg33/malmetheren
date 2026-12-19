scoreboard players set @s lwd.cd 160
execute as @e[type=!#lwdemo:friendly,tag=!lwd.deco,tag=!lwd.keeper,distance=..3.5] run damage @s 4 minecraft:player_attack by @p
effect give @s minecraft:speed 3 2 true
effect give @s minecraft:jump_boost 3 1 true
particle minecraft:sweep_attack ~ ~1 ~ 1.5 0.3 1.5 0 8
playsound minecraft:entity.player.attack.sweep player @a ~ ~ ~ 1 1.3
title @s actionbar {"text":"Flurry!","color":"aqua"}
