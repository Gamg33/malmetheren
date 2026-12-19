tag @s add lwq.in.greenwheel_farmstead
heracles dummy lw.discover.greenwheel_farmstead
execute unless entity @s[tag=lwq.seen.greenwheel_farmstead] run title @s subtitle {"text":"Hearthvale","color":"gray"}
execute unless entity @s[tag=lwq.seen.greenwheel_farmstead] run title @s title {"text":"Greenwheel Farmstead","color":"gold"}
execute unless entity @s[tag=lwq.seen.greenwheel_farmstead] run playsound minecraft:ui.toast.challenge_complete master @s ~ ~ ~ 0.6 1.2
tag @s add lwq.seen.greenwheel_farmstead
