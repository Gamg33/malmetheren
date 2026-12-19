tag @s add lwq.in.cathedral_of_the_rift
heracles dummy lw.discover.cathedral_of_the_rift
execute unless entity @s[tag=lwq.seen.cathedral_of_the_rift] run title @s subtitle {"text":"The Hollow","color":"gray"}
execute unless entity @s[tag=lwq.seen.cathedral_of_the_rift] run title @s title {"text":"Cathedral of the Rift","color":"gold"}
execute unless entity @s[tag=lwq.seen.cathedral_of_the_rift] run playsound minecraft:ui.toast.challenge_complete master @s ~ ~ ~ 0.6 1.2
tag @s add lwq.seen.cathedral_of_the_rift
