scoreboard players set @s lwd.cd 500
effect give @a[distance=..10] minecraft:speed 10 0 true
effect give @a[distance=..10] minecraft:haste 10 0 true
effect give @a[distance=..10] minecraft:strength 10 0 true
particle minecraft:note ~ ~2 ~ 3 1 3 1 30
playsound minecraft:item.goat_horn.sound.1 player @a ~ ~ ~ 1 1
title @s actionbar {"text":"Rally Song!","color":"light_purple"}
