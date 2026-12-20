tag @s add lwq.in.chamber_of_the_ember
heracles dummy lw.discover.chamber_of_the_ember
execute unless entity @s[tag=lwq.seen.chamber_of_the_ember] run title @s subtitle {"text":"Ashen Reach","color":"gray"}
execute unless entity @s[tag=lwq.seen.chamber_of_the_ember] run title @s title {"text":"Chamber of the Ember","color":"gold"}
execute unless entity @s[tag=lwq.seen.chamber_of_the_ember] run playsound minecraft:ui.toast.challenge_complete master @s ~ ~ ~ 0.6 1.2
tag @s add lwq.seen.chamber_of_the_ember
