# Crossbow + 16 Arrows - 35 Marks at the Armory. Server validates position and balance.
execute unless entity @s[x=-16,y=-64,z=-29,dx=12,dy=20,dz=13] run tellraw @s ["",{"text":"[Hall] ","color":"gold"},{"text":"Stand at the Armory counter to buy that.","color":"red"}]
execute unless entity @s[x=-16,y=-64,z=-29,dx=12,dy=20,dz=13] run return 0
execute unless score @s lwd.marks matches 35.. run tellraw @s ["",{"text":"[Hall] ","color":"gold"},{"text":"Crossbow + 16 Arrows costs 35 Marks; you have ","color":"red"},{"score":{"name":"@s","objective":"lwd.marks"},"color":"red"},{"text":".","color":"red"}]
execute unless score @s lwd.marks matches 35.. run return 0
scoreboard players remove @s lwd.marks 35
give @s minecraft:crossbow
give @s minecraft:arrow 16
playsound minecraft:entity.villager.yes player @s ~ ~ ~ 1 1
tellraw @s ["",{"text":"[Hall] ","color":"gold"},"Bought Crossbow + 16 Arrows for 35 Marks. Balance: ",{"score":{"name":"@s","objective":"lwd.marks"},"color":"gold"}]
execute unless score @s lwd.q2 matches 1 run function lwdemo:quest/complete/2
