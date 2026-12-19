tag @e[tag=lwt.aim] remove lwt.aim
scoreboard players set #crew lwt.tmp 0
execute unless entity @e[tag=lwt.aim] run tag @e[tag=lwt.target,type=!#lwtower:flying,distance=..16,sort=nearest,limit=1] add lwt.aim
execute unless entity @e[tag=lwt.aim] run return run scoreboard players set @s lwt.cd 0
function lwtower:tower/aim_head
scoreboard players set #steps lwt.tmp 22
execute positioned ~ ~2.4000000000000004 ~ facing entity @e[tag=lwt.aim,limit=1] eyes run function lwtower:fx/trail_electric_spark
playsound minecraft:block.dispenser.launch block @a[distance=..48] ~ ~ ~ 0.6 1.7
execute if score #crew lwt.tmp matches 0 as @e[tag=lwt.aim,limit=1] run damage @s 4 minecraft:arrow
execute if score #crew lwt.tmp matches 1 as @e[tag=lwt.aim,limit=1] run damage @s 6 minecraft:arrow
scoreboard players set @s lwt.cd 5
execute if score #crew lwt.tmp matches 1 run scoreboard players set @s lwt.cd 4
