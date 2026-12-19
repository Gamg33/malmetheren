tag @s add lwq.in.barrow_of_oaths
heracles dummy lw.discover.barrow_of_oaths
execute unless entity @s[tag=lwq.seen.barrow_of_oaths] run title @s subtitle {"text":"Verdant March","color":"gray"}
execute unless entity @s[tag=lwq.seen.barrow_of_oaths] run title @s title {"text":"The Barrow of Oaths","color":"gold"}
execute unless entity @s[tag=lwq.seen.barrow_of_oaths] run playsound minecraft:ui.toast.challenge_complete master @s ~ ~ ~ 0.6 1.2
tag @s add lwq.seen.barrow_of_oaths
