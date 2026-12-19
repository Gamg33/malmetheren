tag @s add lwq.in.emberwatch_siege
heracles dummy lw.discover.emberwatch_siege
execute unless entity @s[tag=lwq.seen.emberwatch_siege] run title @s subtitle {"text":"Player settlement","color":"gray"}
execute unless entity @s[tag=lwq.seen.emberwatch_siege] run title @s title {"text":"Emberwatch Under Siege","color":"gold"}
execute unless entity @s[tag=lwq.seen.emberwatch_siege] run playsound minecraft:ui.toast.challenge_complete master @s ~ ~ ~ 0.6 1.2
tag @s add lwq.seen.emberwatch_siege
