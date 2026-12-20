# Stand at the centre of Wayfarer Hall and run this once (op). Re-running moves the marker here.
kill @e[type=marker,tag=lwq.site.wayfarer_hall]
summon marker ~ ~ ~ {Tags:["lwq.site","lwq.site.wayfarer_hall"]}
tellraw @s [{"text":"Landmark armed: ","color":"green"},{"text":"Wayfarer Hall","color":"gold"},{"text":" (radius 40)","color":"gray"}]
