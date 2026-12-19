scoreboard players set @s lwd.cd 300
effect give @e[type=!#lwdemo:friendly,tag=!lwd.deco,tag=!lwd.keeper,distance=..6] minecraft:slowness 4 5 true
effect give @e[type=!#lwdemo:friendly,tag=!lwd.deco,tag=!lwd.keeper,distance=..6] minecraft:weakness 4 0 true
effect give @a[distance=..6] minecraft:regeneration 6 0 true
particle minecraft:happy_villager ~ ~0.5 ~ 3 0.3 3 0 80
playsound minecraft:block.azalea_leaves.break player @a ~ ~ ~ 1 0.6
title @s actionbar {"text":"Entangle!","color":"dark_green"}
