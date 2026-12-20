tag @s add lwq.in.rootwoven_shrine
heracles dummy lw.discover.rootwoven_shrine
execute unless entity @s[tag=lwq.seen.rootwoven_shrine] run title @s subtitle {"text":"Verdant March","color":"gray"}
execute unless entity @s[tag=lwq.seen.rootwoven_shrine] run title @s title {"text":"The Rootwoven Shrine","color":"gold"}
execute unless entity @s[tag=lwq.seen.rootwoven_shrine] run playsound minecraft:ui.toast.challenge_complete master @s ~ ~ ~ 0.6 1.2
tag @s add lwq.seen.rootwoven_shrine
