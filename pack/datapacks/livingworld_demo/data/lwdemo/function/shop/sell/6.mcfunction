execute unless entity @s[x=4,y=-64,z=-29,dx=12,dy=20,dz=13] run tellraw @s ["",{"text":"[Hall] ","color":"gold"},{"text":"Stand at the Exchange counter to sell.","color":"red"}]
execute unless entity @s[x=4,y=-64,z=-29,dx=12,dy=20,dz=13] run return 0
execute store result score @s lwd.tmp run clear @s minecraft:gunpowder 0
execute unless score @s lwd.tmp matches 4.. run tellraw @s ["",{"text":"[Hall] ","color":"gold"},{"text":"You need 4 Gunpowder; you have ","color":"red"},{"score":{"name":"@s","objective":"lwd.tmp"},"color":"red"},{"text":".","color":"red"}]
execute unless score @s lwd.tmp matches 4.. run return 0
clear @s minecraft:gunpowder 4
scoreboard players add @s lwd.marks 5
playsound minecraft:block.note_block.bell player @s ~ ~ ~ 1 1.5
tellraw @s ["",{"text":"[Hall] ","color":"gold"},"Sold 4 Gunpowder for 5 Marks. Balance: ",{"score":{"name":"@s","objective":"lwd.marks"},"color":"gold"}]
execute unless score @s lwd.q3 matches 1 run function lwdemo:quest/complete/3
