# Stand at the centre of The Sovereign Vault and run this once (op). Re-running moves the marker here.
kill @e[type=marker,tag=lwq.site.sovereign_vault]
summon marker ~ ~ ~ {Tags:["lwq.site","lwq.site.sovereign_vault"]}
tellraw @s [{"text":"Landmark armed: ","color":"green"},{"text":"The Sovereign Vault","color":"gold"},{"text":" (radius 64)","color":"gray"}]
