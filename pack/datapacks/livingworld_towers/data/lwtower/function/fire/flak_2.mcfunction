tag @e[tag=lwt.aim] remove lwt.aim
scoreboard players set #crew lwt.tmp 0
tag @e[tag=lwt.target,type=#lwtower:flying,distance=..28,sort=nearest,limit=1] add lwt.aim
execute unless entity @e[tag=lwt.aim] run return run scoreboard players set @s lwt.cd 0
function lwtower:tower/aim_head
scoreboard players set #steps lwt.tmp 38
execute positioned ~ ~3.4000000000000004 ~ facing entity @e[tag=lwt.aim,limit=1] eyes run function lwtower:fx/trail_firework
playsound minecraft:entity.firework_rocket.launch block @a[distance=..48] ~ ~ ~ 1.0 1.2
execute if score #crew lwt.tmp matches 0 as @e[tag=lwt.aim,limit=1] run damage @s 9 minecraft:fireworks
execute if score #crew lwt.tmp matches 1 as @e[tag=lwt.aim,limit=1] run damage @s 14 minecraft:fireworks
scoreboard players set @s lwt.cd 16
execute if score #crew lwt.tmp matches 1 run scoreboard players set @s lwt.cd 12
execute at @e[tag=lwt.aim,limit=1] run particle minecraft:flame ~ ~ ~ 0.4 0.4 0.4 0.05 12 force
