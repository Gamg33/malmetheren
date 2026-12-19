tag @s add lwq.in.stonebridge_exchange
heracles dummy lw.discover.stonebridge_exchange
execute unless entity @s[tag=lwq.seen.stonebridge_exchange] run title @s subtitle {"text":"Verdant March","color":"gray"}
execute unless entity @s[tag=lwq.seen.stonebridge_exchange] run title @s title {"text":"Stonebridge Exchange","color":"gold"}
execute unless entity @s[tag=lwq.seen.stonebridge_exchange] run playsound minecraft:ui.toast.challenge_complete master @s ~ ~ ~ 0.6 1.2
tag @s add lwq.seen.stonebridge_exchange
