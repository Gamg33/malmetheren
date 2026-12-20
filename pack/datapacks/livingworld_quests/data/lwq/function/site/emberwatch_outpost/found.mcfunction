tag @s add lwq.in.emberwatch_outpost
heracles dummy lw.discover.emberwatch_outpost
execute unless entity @s[tag=lwq.seen.emberwatch_outpost] run title @s subtitle {"text":"Hearthvale","color":"gray"}
execute unless entity @s[tag=lwq.seen.emberwatch_outpost] run title @s title {"text":"Emberwatch Outpost","color":"gold"}
execute unless entity @s[tag=lwq.seen.emberwatch_outpost] run playsound minecraft:ui.toast.challenge_complete master @s ~ ~ ~ 0.6 1.2
tag @s add lwq.seen.emberwatch_outpost
