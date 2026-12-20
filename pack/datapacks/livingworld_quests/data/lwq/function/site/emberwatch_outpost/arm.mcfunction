# Stand at the centre of Emberwatch Outpost and run this once (op). Re-running moves the marker here.
kill @e[type=marker,tag=lwq.site.emberwatch_outpost]
summon marker ~ ~ ~ {Tags:["lwq.site","lwq.site.emberwatch_outpost"]}
tellraw @s [{"text":"Landmark armed: ","color":"green"},{"text":"Emberwatch Outpost","color":"gold"},{"text":" (radius 56)","color":"gray"}]
