tag @s add lwq.in.sovereign_vault
heracles dummy lw.discover.sovereign_vault
execute unless entity @s[tag=lwq.seen.sovereign_vault] run title @s subtitle {"text":"Ashen Reach","color":"gray"}
execute unless entity @s[tag=lwq.seen.sovereign_vault] run title @s title {"text":"The Sovereign Vault","color":"gold"}
execute unless entity @s[tag=lwq.seen.sovereign_vault] run playsound minecraft:ui.toast.challenge_complete master @s ~ ~ ~ 0.6 1.2
tag @s add lwq.seen.sovereign_vault
