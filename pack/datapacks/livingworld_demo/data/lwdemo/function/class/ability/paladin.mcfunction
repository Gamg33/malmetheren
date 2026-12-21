scoreboard players set @s lwd.cd 400
effect give @a[distance=..8] minecraft:resistance 6 0 true
execute as @e[type=#lwdemo:undead,distance=..5] run damage @s 6 minecraft:magic by @p
particle minecraft:wax_off ~ ~1 ~ 4 1 4 0 80
playsound minecraft:block.beacon.activate player @a ~ ~ ~ 1 1.4
title @s actionbar {"text":"Sacred Aura!","color":"white"}
