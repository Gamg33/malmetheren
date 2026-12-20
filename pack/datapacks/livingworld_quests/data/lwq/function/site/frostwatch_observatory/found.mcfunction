tag @s add lwq.in.frostwatch_observatory
heracles dummy lw.discover.frostwatch_observatory
execute unless entity @s[tag=lwq.seen.frostwatch_observatory] run title @s subtitle {"text":"Frostwatch","color":"gray"}
execute unless entity @s[tag=lwq.seen.frostwatch_observatory] run title @s title {"text":"Frostwatch Observatory","color":"gold"}
execute unless entity @s[tag=lwq.seen.frostwatch_observatory] run playsound minecraft:ui.toast.challenge_complete master @s ~ ~ ~ 0.6 1.2
tag @s add lwq.seen.frostwatch_observatory
