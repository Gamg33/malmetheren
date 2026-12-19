# Stand at the centre of The Buried Foundry and run this once (op). Re-running moves the marker here.
kill @e[type=marker,tag=lwq.site.buried_foundry]
summon marker ~ ~ ~ {Tags:["lwq.site","lwq.site.buried_foundry"]}
tellraw @s [{"text":"Landmark armed: ","color":"green"},{"text":"The Buried Foundry","color":"gold"},{"text":" (radius 32)","color":"gray"}]
