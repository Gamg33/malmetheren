tag @s add lwq.in.lanternless_crossing
heracles dummy lw.discover.lanternless_crossing
execute unless entity @s[tag=lwq.seen.lanternless_crossing] run title @s subtitle {"text":"The Hollow","color":"gray"}
execute unless entity @s[tag=lwq.seen.lanternless_crossing] run title @s title {"text":"The Lanternless Crossing","color":"gold"}
execute unless entity @s[tag=lwq.seen.lanternless_crossing] run playsound minecraft:ui.toast.challenge_complete master @s ~ ~ ~ 0.6 1.2
tag @s add lwq.seen.lanternless_crossing
