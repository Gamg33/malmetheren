tag @s add lwq.in.citadel_of_dawn
heracles dummy lw.discover.citadel_of_dawn
execute unless entity @s[tag=lwq.seen.citadel_of_dawn] run title @s subtitle {"text":"Player settlement","color":"gray"}
execute unless entity @s[tag=lwq.seen.citadel_of_dawn] run title @s title {"text":"The Citadel of Dawn","color":"gold"}
execute unless entity @s[tag=lwq.seen.citadel_of_dawn] run playsound minecraft:ui.toast.challenge_complete master @s ~ ~ ~ 0.6 1.2
tag @s add lwq.seen.citadel_of_dawn
