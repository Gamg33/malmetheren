function lwdemo:trial/end_common
title @a[tag=lwd.trial_p] times 10 70 20
title @a[tag=lwd.trial_p] title {"text":"The Line Held","color":"green","bold":true}
playsound minecraft:ui.toast.challenge_complete master @a[tag=lwd.trial_p] ~ ~ ~ 1 1
# Rewards: first win = quest reward + resource crate choice (claimed once); repeat wins = 10 Marks.
execute as @a[tag=lwd.trial_p] if score @s lwd.q7 matches 1 run scoreboard players add @s lwd.marks 10
execute as @a[tag=lwd.trial_p] if score @s lwd.q7 matches 1 run tellraw @s ["",{"text":"[Hall] ","color":"gold"},"Repeat victory: +10 Marks."]
execute as @a[tag=lwd.trial_p] unless score @s lwd.q7 matches 1 run scoreboard players set @s lwd.crate_ok 1
execute as @a[tag=lwd.trial_p] unless score @s lwd.q7 matches 1 run function lwdemo:quest/complete/7
execute as @a[tag=lwd.trial_p,scores={lwd.crate_ok=1}] run function lwdemo:trial/crate_offer
scoreboard players add @a[tag=lwd.trial_p] lwd.trials 1
tag @a remove lwd.trial_p
