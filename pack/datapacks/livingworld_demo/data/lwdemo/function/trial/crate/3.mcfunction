execute unless score @s lwd.crate_ok matches 1 run tellraw @s ["",{"text":"[Hall] ","color":"gold"},{"text":"You have no crate to claim.","color":"red"}]
execute unless score @s lwd.crate_ok matches 1 run return 0
scoreboard players set @s lwd.crate_ok 0
scoreboard players add @s lwd.marks 60
give @s minecraft:cooked_beef 16
give @s minecraft:golden_apple 4
tellraw @s ["",{"text":"[Hall] ","color":"gold"},"Claimed the Quartermaster Crate."]
