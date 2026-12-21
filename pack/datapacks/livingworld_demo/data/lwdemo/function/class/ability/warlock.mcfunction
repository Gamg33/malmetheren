execute unless entity @e[type=!#lwdemo:friendly,tag=!lwd.deco,tag=!lwd.keeper,distance=..12] run title @s actionbar {"text":"Nothing to siphon.","color":"gray"}
execute unless entity @e[type=!#lwdemo:friendly,tag=!lwd.deco,tag=!lwd.keeper,distance=..12] run return 0
scoreboard players set @s lwd.cd 160
execute as @e[type=!#lwdemo:friendly,tag=!lwd.deco,tag=!lwd.keeper,distance=..12,sort=nearest,limit=1] at @s run function lwdemo:class/ability/warlock_hit
effect give @s minecraft:regeneration 3 2 true
playsound minecraft:entity.evoker.cast_spell player @a ~ ~ ~ 1 0.6
title @s actionbar {"text":"Eldritch Siphon!","color":"dark_gray"}
