execute unless entity @e[type=!#lwdemo:friendly,tag=!lwd.deco,tag=!lwd.keeper,distance=..24] run title @s actionbar {"text":"No quarry in range.","color":"gray"}
execute unless entity @e[type=!#lwdemo:friendly,tag=!lwd.deco,tag=!lwd.keeper,distance=..24] run return 0
scoreboard players set @s lwd.cd 200
execute as @e[type=!#lwdemo:friendly,tag=!lwd.deco,tag=!lwd.keeper,distance=..24,sort=nearest,limit=1] at @s run function lwdemo:class/ability/ranger_hit
playsound minecraft:entity.arrow.hit_player player @s ~ ~ ~ 1 0.8
title @s actionbar {"text":"Quarry marked!","color":"green"}
