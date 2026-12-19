tag @s add lwq.in.wayfarer_hall
heracles dummy lw.discover.wayfarer_hall
execute unless entity @s[tag=lwq.seen.wayfarer_hall] run title @s subtitle {"text":"Hearthvale","color":"gray"}
execute unless entity @s[tag=lwq.seen.wayfarer_hall] run title @s title {"text":"Wayfarer Hall","color":"gold"}
execute unless entity @s[tag=lwq.seen.wayfarer_hall] run playsound minecraft:ui.toast.challenge_complete master @s ~ ~ ~ 0.6 1.2
tag @s add lwq.seen.wayfarer_hall
