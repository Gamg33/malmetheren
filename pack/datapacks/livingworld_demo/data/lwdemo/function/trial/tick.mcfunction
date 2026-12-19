# No offline or absentee sieges: the trial pauses when nobody is near and is called off after 30 s.
execute positioned 0 -60 -110 unless entity @a[tag=lwd.trial_p,distance=..64] run scoreboard players add #idle lwd.data 1
execute positioned 0 -60 -110 if entity @a[tag=lwd.trial_p,distance=..64] run scoreboard players set #idle lwd.data 0
execute if score #idle lwd.data matches 600.. run function lwdemo:trial/abort
execute if score #idle lwd.data matches 1.. run return 0
# Siege mobs that reach the keeper damage the ward, then vanish (no loot).
execute as @e[tag=lwd.siege] at @s if entity @e[tag=lwd.keeper,distance=..2.5] run function lwdemo:trial/ward_hit
execute as @e[tag=lwd.siege] positioned 0 -60 -110 unless entity @s[distance=..48] run tp @s 0 -60 -134
execute if score #ward lwd.data matches ..0 run function lwdemo:trial/defeat
execute unless score #trial lwd.data matches 1 run return 0
execute store result bossbar lwdemo:ward value run scoreboard players get #ward lwd.data
execute unless entity @e[tag=lwd.siege] run function lwdemo:trial/between_waves
