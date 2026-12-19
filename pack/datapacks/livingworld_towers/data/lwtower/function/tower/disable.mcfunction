scoreboard players set @s lwt.hp 0
tag @s add lwt.off
playsound minecraft:block.anvil.break block @a[distance=..32] ~ ~ ~ 1 0.8
tellraw @a[distance=..48] ["",{"text":"[Towers] ","color":"aqua"},{"text":"A tower has been knocked out! Stand next to it and click ","color":"red"},{"text":"[Repair]","color":"yellow","clickEvent":{"action":"run_command","value":"/trigger lwt.act set 4"}}]
