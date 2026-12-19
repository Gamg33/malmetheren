# Stand at the centre of Emberwatch Under Siege and run this once (op). Re-running moves the marker here.
kill @e[type=marker,tag=lwq.site.emberwatch_siege]
summon marker ~ ~ ~ {Tags:["lwq.site","lwq.site.emberwatch_siege"]}
tellraw @s [{"text":"Landmark armed: ","color":"green"},{"text":"Emberwatch Under Siege","color":"gold"},{"text":" (radius 64)","color":"gray"}]
