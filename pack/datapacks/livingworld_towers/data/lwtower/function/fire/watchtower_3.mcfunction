execute unless entity @e[tag=lwt.target,distance=..48] run return run scoreboard players set @s lwt.cd 0
effect give @e[tag=lwt.target,distance=..48] minecraft:glowing 3 0 true
effect give @e[tag=lwt.target,distance=..48] minecraft:weakness 3 0 true
effect give @e[tag=lwt.target,distance=..48] minecraft:slowness 3 0 true
scoreboard players set @s lwt.cd 40
