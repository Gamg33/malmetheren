scoreboard players set @s lwd.cd 400
effect give @a[distance=..8] minecraft:instant_health 1 0 true
effect give @a[distance=..8] minecraft:regeneration 5 0 true
execute as @e[type=#lwdemo:undead,distance=..6] run damage @s 6 minecraft:magic by @p
particle minecraft:end_rod ~ ~0.2 ~ 4 0.2 4 0.02 120
playsound minecraft:block.amethyst_block.chime player @a ~ ~ ~ 1 1.2
title @s actionbar {"text":"Ward Circle!","color":"yellow"}
