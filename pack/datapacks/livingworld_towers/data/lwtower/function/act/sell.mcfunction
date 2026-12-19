execute unless entity @e[type=minecraft:marker,tag=lwt.tower,distance=..3] run return run tellraw @s ["",{"text":"[Towers] ","color":"aqua"},{"text":"Stand next to a tower to sell it.","color":"red"}]
execute unless score @s lwd.marks matches -2147483648.. run scoreboard players set @s lwd.marks 0
execute store result score #ok lwt.tmp run function lwtower:gate/build_phase
execute if score #ok lwt.tmp matches 0 run return run tellraw @s ["",{"text":"[Towers] ","color":"aqua"},{"text":"You cannot sell towers while a wave is attacking.","color":"red"}]
execute as @e[type=minecraft:marker,tag=lwt.tower,distance=..3,sort=nearest,limit=1] at @s run function lwtower:tower/read
execute unless score #owner lwt.tmp = @s lwt.pid unless entity @s[tag=lwt.admin] run return run tellraw @s ["",{"text":"[Towers] ","color":"aqua"},{"text":"Only the player who built this tower can sell it.","color":"red"}]
scoreboard players operation @s lwd.marks += #refund lwt.tmp
execute as @e[type=minecraft:marker,tag=lwt.tower,distance=..3,sort=nearest,limit=1] at @s run function lwtower:tower/remove
playsound minecraft:entity.item.pickup block @a[distance=..16] ~ ~ ~ 1 0.8
tellraw @s ["",{"text":"[Towers] ","color":"aqua"},"Tower sold for ",{"score":{"name":"#refund","objective":"lwt.tmp"},"color":"gold"}," Marks."]
