execute unless entity @e[tag=lwt.target,distance=..8] run return run scoreboard players set @s lwt.cd 0
execute as @e[tag=lwt.target,distance=..8] run damage @s 3 minecraft:magic
effect give @e[tag=lwt.target,distance=..8] minecraft:slowness 3 2 true
particle minecraft:witch ~ ~1 ~ 4.0 0.3 4.0 0 84 force
particle minecraft:reverse_portal ~ ~4 ~ 0.2 0.4 0.2 0.3 30 force
playsound minecraft:block.amethyst_block.resonate block @a[distance=..32] ~ ~ ~ 1.2 0.8
scoreboard players set @s lwt.cd 45
