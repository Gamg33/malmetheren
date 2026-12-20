tag @s add lwq.in.deepwheel_excavator
heracles dummy lw.discover.deepwheel_excavator
execute unless entity @s[tag=lwq.seen.deepwheel_excavator] run title @s subtitle {"text":"Ironspine","color":"gray"}
execute unless entity @s[tag=lwq.seen.deepwheel_excavator] run title @s title {"text":"Deepwheel Excavator","color":"gold"}
execute unless entity @s[tag=lwq.seen.deepwheel_excavator] run playsound minecraft:ui.toast.challenge_complete master @s ~ ~ ~ 0.6 1.2
tag @s add lwq.seen.deepwheel_excavator
