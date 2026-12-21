execute unless score #trial lwd.data matches 1 run return fail
execute unless score #phase lwd.data matches 1 run tellraw @s ["",{"text":"[Hall] ","color":"gold"},{"text":"There is no build phase to skip right now.","color":"red"}]
execute unless score #phase lwd.data matches 1 run return fail
execute unless entity @s[tag=lwd.trial_p] run return fail
tag @s add lwd.ready
tellraw @a[tag=lwd.trial_p] ["",{"text":"[Hall] ","color":"gold"},{"selector":"@s"},{"text":" is ready.","color":"green"}]
execute unless entity @a[tag=lwd.trial_p,tag=!lwd.ready] if score #cool lwd.data matches 61.. run scoreboard players set #cool lwd.data 60
execute unless entity @a[tag=lwd.trial_p,tag=!lwd.ready] run tellraw @a[tag=lwd.trial_p] ["",{"text":"[Hall] ","color":"gold"},{"text":"Everyone is ready. The wave comes in 3 seconds!","color":"red"}]
