# 8 Lapis Lazuli - 10 Marks at the Exchange. Server validates position and balance.
execute unless entity @s[x=4,y=-64,z=-29,dx=12,dy=20,dz=13] run tellraw @s ["",{"text":"[Hall] ","color":"gold"},{"text":"Stand at the Exchange counter to buy that.","color":"red"}]
execute unless entity @s[x=4,y=-64,z=-29,dx=12,dy=20,dz=13] run return 0
execute unless score @s lwd.marks matches 10.. run tellraw @s ["",{"text":"[Hall] ","color":"gold"},{"text":"8 Lapis Lazuli costs 10 Marks; you have ","color":"red"},{"score":{"name":"@s","objective":"lwd.marks"},"color":"red"},{"text":".","color":"red"}]
execute unless score @s lwd.marks matches 10.. run return 0
scoreboard players remove @s lwd.marks 10
give @s minecraft:lapis_lazuli 8
playsound minecraft:entity.villager.yes player @s ~ ~ ~ 1 1
tellraw @s ["",{"text":"[Hall] ","color":"gold"},"Bought 8 Lapis Lazuli for 10 Marks. Balance: ",{"score":{"name":"@s","objective":"lwd.marks"},"color":"gold"}]
execute unless score @s lwd.q4 matches 1 run function lwdemo:quest/complete/4
