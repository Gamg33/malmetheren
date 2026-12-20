# Stand at the centre of The Rootwoven Shrine and run this once (op). Re-running moves the marker here.
kill @e[type=marker,tag=lwq.site.rootwoven_shrine]
summon marker ~ ~ ~ {Tags:["lwq.site","lwq.site.rootwoven_shrine"]}
tellraw @s [{"text":"Landmark armed: ","color":"green"},{"text":"The Rootwoven Shrine","color":"gold"},{"text":" (radius 40)","color":"gray"}]
