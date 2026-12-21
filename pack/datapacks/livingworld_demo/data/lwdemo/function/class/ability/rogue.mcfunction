scoreboard players set @s lwd.cd 300
effect give @s minecraft:invisibility 4 0 true
effect give @s minecraft:speed 4 1 true
effect give @e[type=!#lwdemo:friendly,tag=!lwd.deco,tag=!lwd.keeper,distance=..5] minecraft:blindness 3 0 true
particle minecraft:large_smoke ~ ~1 ~ 1 1 1 0.02 80
playsound minecraft:entity.ender_dragon.flap player @a ~ ~ ~ 0.6 1.6
title @s actionbar {"text":"Smoke Step!","color":"gray"}
