execute unless score @s lwd.crate_ok matches 1 run tellraw @s ["",{"text":"[Hall] ","color":"gold"},{"text":"You have no crate to claim.","color":"red"}]
execute unless score @s lwd.crate_ok matches 1 run return 0
scoreboard players set @s lwd.crate_ok 0
give @s minecraft:stone_bricks 64
give @s minecraft:oak_planks 64
give @s minecraft:glass 32
give @s minecraft:lantern 16
tellraw @s ["",{"text":"[Hall] ","color":"gold"},"Claimed the Builder Crate."]
