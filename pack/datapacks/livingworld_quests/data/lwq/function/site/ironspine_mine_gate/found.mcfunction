tag @s add lwq.in.ironspine_mine_gate
heracles dummy lw.discover.ironspine_mine_gate
execute unless entity @s[tag=lwq.seen.ironspine_mine_gate] run title @s subtitle {"text":"Ironspine","color":"gray"}
execute unless entity @s[tag=lwq.seen.ironspine_mine_gate] run title @s title {"text":"Ironspine Mine Gate","color":"gold"}
execute unless entity @s[tag=lwq.seen.ironspine_mine_gate] run playsound minecraft:ui.toast.challenge_complete master @s ~ ~ ~ 0.6 1.2
tag @s add lwq.seen.ironspine_mine_gate
