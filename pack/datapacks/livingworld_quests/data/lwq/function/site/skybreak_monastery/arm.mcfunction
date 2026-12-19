# Stand at the centre of The Skybreak Monastery and run this once (op). Re-running moves the marker here.
kill @e[type=marker,tag=lwq.site.skybreak_monastery]
summon marker ~ ~ ~ {Tags:["lwq.site","lwq.site.skybreak_monastery"]}
tellraw @s [{"text":"Landmark armed: ","color":"green"},{"text":"The Skybreak Monastery","color":"gold"},{"text":" (radius 64)","color":"gray"}]
