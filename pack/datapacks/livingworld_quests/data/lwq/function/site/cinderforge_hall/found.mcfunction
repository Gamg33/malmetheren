tag @s add lwq.in.cinderforge_hall
heracles dummy lw.discover.cinderforge_hall
execute unless entity @s[tag=lwq.seen.cinderforge_hall] run title @s subtitle {"text":"Ironspine","color":"gray"}
execute unless entity @s[tag=lwq.seen.cinderforge_hall] run title @s title {"text":"Cinderforge Hall","color":"gold"}
execute unless entity @s[tag=lwq.seen.cinderforge_hall] run playsound minecraft:ui.toast.challenge_complete master @s ~ ~ ~ 0.6 1.2
tag @s add lwq.seen.cinderforge_hall
