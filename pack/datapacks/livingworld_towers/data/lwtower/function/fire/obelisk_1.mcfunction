execute unless entity @e[tag=lwt.target,distance=..7] run return run scoreboard players set @s lwt.cd 0
execute as @e[tag=lwt.target,distance=..7] run damage @s 2 minecraft:magic
effect give @e[tag=lwt.target,distance=..7] minecraft:slowness 3 1 true
particle minecraft:witch ~ ~1 ~ 3.5 0.3 3.5 0 76 force
particle minecraft:reverse_portal ~ ~4 ~ 0.2 0.4 0.2 0.3 30 force
playsound minecraft:block.amethyst_block.resonate block @a[distance=..32] ~ ~ ~ 1.2 0.8
scoreboard players set @s lwt.cd 50
