tag @s add lwq.in.wound_of_night
heracles dummy lw.discover.wound_of_night
execute unless entity @s[tag=lwq.seen.wound_of_night] run title @s subtitle {"text":"Wound of Night","color":"gray"}
execute unless entity @s[tag=lwq.seen.wound_of_night] run title @s title {"text":"The Wound of Night","color":"gold"}
execute unless entity @s[tag=lwq.seen.wound_of_night] run playsound minecraft:ui.toast.challenge_complete master @s ~ ~ ~ 0.6 1.2
tag @s add lwq.seen.wound_of_night
