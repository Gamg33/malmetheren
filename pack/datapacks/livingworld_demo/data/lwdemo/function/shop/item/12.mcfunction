# Iron Chestplate - 25 Marks at the Armory. Server validates position and balance.
execute unless entity @s[x=-16,y=-64,z=-29,dx=12,dy=20,dz=13] run tellraw @s ["",{"text":"[Hall] ","color":"gold"},{"text":"Stand at the Armory counter to buy that.","color":"red"}]
execute unless entity @s[x=-16,y=-64,z=-29,dx=12,dy=20,dz=13] run return 0
execute unless score @s lwd.marks matches 25.. run tellraw @s ["",{"text":"[Hall] ","color":"gold"},{"text":"Iron Chestplate costs 25 Marks; you have ","color":"red"},{"score":{"name":"@s","objective":"lwd.marks"},"color":"red"},{"text":".","color":"red"}]
execute unless score @s lwd.marks matches 25.. run return 0
scoreboard players remove @s lwd.marks 25
give @s minecraft:iron_chestplate
playsound minecraft:entity.villager.yes player @s ~ ~ ~ 1 1
tellraw @s ["",{"text":"[Hall] ","color":"gold"},"Bought Iron Chestplate for 25 Marks. Balance: ",{"score":{"name":"@s","objective":"lwd.marks"},"color":"gold"}]
execute unless score @s lwd.q2 matches 1 run function lwdemo:quest/complete/2
