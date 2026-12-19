scoreboard players set @s lwd.cd 240
execute as @e[type=!#lwdemo:friendly,tag=!lwd.deco,tag=!lwd.keeper,distance=..5] run damage @s 6 minecraft:magic by @p
execute as @e[type=!#lwdemo:friendly,tag=!lwd.deco,tag=!lwd.keeper,distance=..5] run data merge entity @s {Fire:80s}
particle minecraft:flame ~ ~1 ~ 2.5 0.6 2.5 0.05 150
playsound minecraft:item.firecharge.use player @a ~ ~ ~ 1 0.8
title @s actionbar {"text":"Flame Burst!","color":"dark_purple"}
