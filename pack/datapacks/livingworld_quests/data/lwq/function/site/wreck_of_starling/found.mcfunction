tag @s add lwq.in.wreck_of_starling
heracles dummy lw.discover.wreck_of_starling
execute unless entity @s[tag=lwq.seen.wreck_of_starling] run title @s subtitle {"text":"Saltwind Coast","color":"gray"}
execute unless entity @s[tag=lwq.seen.wreck_of_starling] run title @s title {"text":"The Wreck of Starling","color":"gold"}
execute unless entity @s[tag=lwq.seen.wreck_of_starling] run playsound minecraft:ui.toast.challenge_complete master @s ~ ~ ~ 0.6 1.2
tag @s add lwq.seen.wreck_of_starling
