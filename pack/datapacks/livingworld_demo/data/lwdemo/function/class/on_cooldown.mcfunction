scoreboard players operation @s lwd.tmp = @s lwd.cd
scoreboard players add @s lwd.tmp 19
scoreboard players set #20 lwd.data 20
scoreboard players operation @s lwd.tmp /= #20 lwd.data
title @s actionbar ["",{"text":"Recharging: ","color":"gray"},{"score":{"name":"@s","objective":"lwd.tmp"},"color":"yellow"},{"text":"s","color":"gray"}]
