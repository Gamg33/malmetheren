tag @s add lwq.in.saltwind_skyport
heracles dummy lw.discover.saltwind_skyport
execute unless entity @s[tag=lwq.seen.saltwind_skyport] run title @s subtitle {"text":"Saltwind Coast","color":"gray"}
execute unless entity @s[tag=lwq.seen.saltwind_skyport] run title @s title {"text":"Saltwind Skyport","color":"gold"}
execute unless entity @s[tag=lwq.seen.saltwind_skyport] run playsound minecraft:ui.toast.challenge_complete master @s ~ ~ ~ 0.6 1.2
tag @s add lwq.seen.saltwind_skyport
