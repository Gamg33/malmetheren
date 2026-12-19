execute unless entity @e[type=minecraft:marker,tag=lwt.tower,distance=..3] run return run tellraw @s ["",{"text":"[Towers] ","color":"aqua"},{"text":"Stand next to a tower to repair it.","color":"red"}]
execute if score @s lwt.repcd matches 1.. run return run tellraw @s ["",{"text":"[Towers] ","color":"aqua"},{"text":"Catch your breath a moment before repairing again.","color":"yellow"}]
execute as @e[type=minecraft:marker,tag=lwt.tower,distance=..3,sort=nearest,limit=1] at @s run function lwtower:tower/read
execute if score #hp lwt.tmp >= #maxhp lwt.tmp run return run tellraw @s ["",{"text":"[Towers] ","color":"aqua"},{"text":"This tower is in full repair.","color":"yellow"}]
scoreboard players set @s lwt.repcd 40
execute as @e[type=minecraft:marker,tag=lwt.tower,distance=..3,sort=nearest,limit=1] at @s run function lwtower:tower/repair
playsound minecraft:block.anvil.use block @a[distance=..16] ~ ~ ~ 0.6 1.6
execute as @e[type=minecraft:marker,tag=lwt.tower,distance=..3,sort=nearest,limit=1] at @s run function lwtower:tower/read
tellraw @s ["",{"text":"[Towers] ","color":"aqua"},"Repaired: ",{"score":{"name":"#hp","objective":"lwt.tmp"},"color":"green"},"/",{"score":{"name":"#maxhp","objective":"lwt.tmp"}}," HP."]
