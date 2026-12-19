tag @s add lwq.in.buried_foundry
heracles dummy lw.discover.buried_foundry
execute unless entity @s[tag=lwq.seen.buried_foundry] run title @s subtitle {"text":"Ironspine","color":"gray"}
execute unless entity @s[tag=lwq.seen.buried_foundry] run title @s title {"text":"The Buried Foundry","color":"gold"}
execute unless entity @s[tag=lwq.seen.buried_foundry] run playsound minecraft:ui.toast.challenge_complete master @s ~ ~ ~ 0.6 1.2
tag @s add lwq.seen.buried_foundry
