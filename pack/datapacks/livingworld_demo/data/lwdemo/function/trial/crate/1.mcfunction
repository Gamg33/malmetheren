execute unless score @s lwd.crate_ok matches 1 run tellraw @s ["",{"text":"[Hall] ","color":"gold"},{"text":"You have no crate to claim.","color":"red"}]
execute unless score @s lwd.crate_ok matches 1 run return 0
scoreboard players set @s lwd.crate_ok 0
give @s minecraft:coal 16
give @s minecraft:iron_ingot 8
give @s minecraft:gold_ingot 4
give @s minecraft:diamond 2
tellraw @s ["",{"text":"[Hall] ","color":"gold"},"Claimed the Ore Crate."]
