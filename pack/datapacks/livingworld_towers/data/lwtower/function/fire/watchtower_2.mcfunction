execute unless entity @e[tag=lwt.target,distance=..40] run return run scoreboard players set @s lwt.cd 0
effect give @e[tag=lwt.target,distance=..40] minecraft:glowing 3 0 true
scoreboard players set @s lwt.cd 40
