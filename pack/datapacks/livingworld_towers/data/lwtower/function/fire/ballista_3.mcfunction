tag @e[tag=lwt.aim] remove lwt.aim
scoreboard players set #crew lwt.tmp 0
scoreboard players set #steps lwt.tmp 56
execute as @p[distance=..2.5,gamemode=!spectator] at @s anchored eyes positioned ^ ^ ^ run function lwtower:crew/ray
execute if score #crew lwt.tmp matches 1 unless entity @e[tag=lwt.aim,distance=..28] run scoreboard players set #crew lwt.tmp 0
execute if score #crew lwt.tmp matches 0 run tag @e[tag=lwt.aim] remove lwt.aim
execute unless entity @e[tag=lwt.aim] run tag @e[tag=lwt.target,type=#lwtower:elite,distance=..28,sort=nearest,limit=1] add lwt.aim
execute unless entity @e[tag=lwt.aim] run tag @e[tag=lwt.target,type=!#lwtower:flying,distance=..28,sort=nearest,limit=1] add lwt.aim
execute unless entity @e[tag=lwt.aim] run return run scoreboard players set @s lwt.cd 0
function lwtower:tower/aim_head
scoreboard players set #steps lwt.tmp 38
execute positioned ~ ~2.6 ~ facing entity @e[tag=lwt.aim,limit=1] eyes run function lwtower:fx/trail_crit
playsound minecraft:item.crossbow.shoot block @a[distance=..48] ~ ~ ~ 1.0 0.8
execute if score #crew lwt.tmp matches 0 as @e[tag=lwt.aim,limit=1] run damage @s 13 minecraft:arrow
execute if score #crew lwt.tmp matches 1 as @e[tag=lwt.aim,limit=1] run damage @s 20 minecraft:arrow
scoreboard players set @s lwt.cd 22
execute if score #crew lwt.tmp matches 1 run scoreboard players set @s lwt.cd 16
execute at @e[tag=lwt.aim,limit=1] run particle minecraft:damage_indicator ~ ~1.2 ~ 0.2 0.2 0.2 0 3
