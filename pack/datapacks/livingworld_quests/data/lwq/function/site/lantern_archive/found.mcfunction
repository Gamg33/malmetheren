tag @s add lwq.in.lantern_archive
heracles dummy lw.discover.lantern_archive
execute unless entity @s[tag=lwq.seen.lantern_archive] run title @s subtitle {"text":"Verdant March","color":"gray"}
execute unless entity @s[tag=lwq.seen.lantern_archive] run title @s title {"text":"The Lantern Archive","color":"gold"}
execute unless entity @s[tag=lwq.seen.lantern_archive] run playsound minecraft:ui.toast.challenge_complete master @s ~ ~ ~ 0.6 1.2
tag @s add lwq.seen.lantern_archive
