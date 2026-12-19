tag @s add lwq.in.war_room
heracles dummy lw.discover.war_room
execute unless entity @s[tag=lwq.seen.war_room] run title @s subtitle {"text":"Hearthvale","color":"gray"}
execute unless entity @s[tag=lwq.seen.war_room] run title @s title {"text":"The War Room","color":"gold"}
execute unless entity @s[tag=lwq.seen.war_room] run playsound minecraft:ui.toast.challenge_complete master @s ~ ~ ~ 0.6 1.2
tag @s add lwq.seen.war_room
