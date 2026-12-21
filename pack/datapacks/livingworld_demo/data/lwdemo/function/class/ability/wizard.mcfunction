scoreboard players set @s lwd.cd 200
execute as @e[type=!#lwdemo:friendly,tag=!lwd.deco,tag=!lwd.keeper,distance=..6] run damage @s 5 minecraft:magic by @p
effect give @e[type=!#lwdemo:friendly,tag=!lwd.deco,tag=!lwd.keeper,distance=..6] minecraft:slowness 4 3 true
particle minecraft:snowflake ~ ~1 ~ 3 0.5 3 0.05 200
playsound minecraft:block.glass.break player @a ~ ~ ~ 1 0.6
title @s actionbar {"text":"Frost Nova!","color":"aqua"}
