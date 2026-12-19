scoreboard players remove @s lwt.life 1
effect give @e[tag=lwt.target,distance=..1.8] minecraft:slowness 2 2 true
execute as @e[tag=lwt.target,distance=..1.8] run damage @s 2 minecraft:cactus
particle minecraft:crit ~ ~0.2 ~ 0.6 0 0.6 0 2
execute if score @s lwt.life matches ..0 run kill @e[type=minecraft:block_display,tag=lwt.trapfx,distance=..1]
execute if score @s lwt.life matches ..0 run kill @s
