particle minecraft:electric_spark ~ ~ ~ 0 0 0 0 1 force
scoreboard players remove #steps lwt.tmp 1
execute if score #steps lwt.tmp matches 1.. unless entity @e[tag=lwt.aim,distance=..0.8] positioned ^ ^ ^0.8 run function lwtower:fx/trail_electric_spark
