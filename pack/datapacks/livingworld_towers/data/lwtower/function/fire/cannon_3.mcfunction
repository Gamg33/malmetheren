tag @e[tag=lwt.aim] remove lwt.aim
scoreboard players set #crew lwt.tmp 0
scoreboard players set #steps lwt.tmp 52
execute as @p[distance=..2.5,gamemode=!spectator] at @s anchored eyes positioned ^ ^ ^ run function lwtower:crew/ray
execute if score #crew lwt.tmp matches 1 unless entity @e[tag=lwt.aim,distance=4....26] run scoreboard players set #crew lwt.tmp 0
execute if score #crew lwt.tmp matches 0 run tag @e[tag=lwt.aim] remove lwt.aim
execute unless entity @e[tag=lwt.aim] run tag @e[tag=lwt.target,type=#lwtower:elite,distance=4....26,sort=nearest,limit=1] add lwt.aim
execute unless entity @e[tag=lwt.aim] run tag @e[tag=lwt.target,type=!#lwtower:flying,distance=4....26,sort=nearest,limit=1] add lwt.aim
execute unless entity @e[tag=lwt.aim] run return run scoreboard players set @s lwt.cd 0
function lwtower:tower/aim_head
scoreboard players set #steps lwt.tmp 35
execute positioned ~ ~2.1 ~ facing entity @e[tag=lwt.aim,limit=1] eyes run function lwtower:fx/trail_smoke
playsound minecraft:entity.generic.explode block @a[distance=..48] ~ ~ ~ 1.2 1.3
execute if score #crew lwt.tmp matches 0 as @e[tag=lwt.aim,limit=1] run damage @s 28 minecraft:explosion
execute if score #crew lwt.tmp matches 1 as @e[tag=lwt.aim,limit=1] run damage @s 42 minecraft:explosion
scoreboard players set @s lwt.cd 70
execute if score #crew lwt.tmp matches 1 run scoreboard players set @s lwt.cd 52
execute at @e[tag=lwt.aim,limit=1] run particle minecraft:explosion ~ ~1 ~ 0.5 0.5 0.5 0 3 force
execute at @e[tag=lwt.aim,limit=1] as @e[tag=lwt.target,tag=!lwt.aim,distance=..3.5] run damage @s 11 minecraft:explosion
