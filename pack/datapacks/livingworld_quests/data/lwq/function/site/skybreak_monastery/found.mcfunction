tag @s add lwq.in.skybreak_monastery
heracles dummy lw.discover.skybreak_monastery
execute unless entity @s[tag=lwq.seen.skybreak_monastery] run title @s subtitle {"text":"Skybreak Isles","color":"gray"}
execute unless entity @s[tag=lwq.seen.skybreak_monastery] run title @s title {"text":"The Skybreak Monastery","color":"gold"}
execute unless entity @s[tag=lwq.seen.skybreak_monastery] run playsound minecraft:ui.toast.challenge_complete master @s ~ ~ ~ 0.6 1.2
tag @s add lwq.seen.skybreak_monastery
