execute unless entity @e[type=minecraft:marker,tag=lwt.tower,distance=..3] run return run tellraw @s ["",{"text":"[Towers] ","color":"aqua"},{"text":"Stand next to a tower to upgrade it.","color":"red"}]
execute unless score @s lwd.marks matches -2147483648.. run scoreboard players set @s lwd.marks 0
execute store result score #ok lwt.tmp run function lwtower:gate/build_phase
execute if score #ok lwt.tmp matches 0 run return run tellraw @s ["",{"text":"[Towers] ","color":"aqua"},{"text":"The wave is on! Upgrade during the build phase.","color":"red"}]
execute as @e[type=minecraft:marker,tag=lwt.tower,distance=..3,sort=nearest,limit=1] at @s run function lwtower:tower/read
execute if score #lvl lwt.tmp matches 3.. run return run tellraw @s ["",{"text":"[Towers] ","color":"aqua"},{"text":"This tower is already at level III.","color":"yellow"}]
execute if score @s lwd.marks < #upcost lwt.tmp run return run tellraw @s ["",{"text":"[Towers] ","color":"aqua"},{"text":"Not enough Marks: the upgrade costs ","color":"red"},{"score":{"name":"#upcost","objective":"lwt.tmp"},"color":"gold"},{"text":".","color":"red"}]
scoreboard players operation @s lwd.marks -= #upcost lwt.tmp
execute as @e[type=minecraft:marker,tag=lwt.tower,distance=..3,sort=nearest,limit=1] at @s run function lwtower:tower/level_up
playsound minecraft:block.smithing_table.use block @a[distance=..16] ~ ~ ~ 1 1
tellraw @s ["",{"text":"[Towers] ","color":"aqua"},{"text":"Upgraded! ","color":"green"},{"text":"[Tower menu]","color":"aqua","clickEvent":{"action":"run_command","value":"/trigger lwt.act set 1"}}]
