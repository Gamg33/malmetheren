execute if entity @e[tag=lwt.target,distance=..1.3] run return run function lwtower:crew/hit
scoreboard players remove #steps lwt.tmp 1
execute if score #steps lwt.tmp matches 1.. if block ~ ~ ~ #lwtower:see_through positioned ^ ^ ^0.5 run function lwtower:crew/ray
