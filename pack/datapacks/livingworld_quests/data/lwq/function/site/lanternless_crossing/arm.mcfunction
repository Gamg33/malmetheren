# Stand at the centre of The Lanternless Crossing and run this once (op). Re-running moves the marker here.
kill @e[type=marker,tag=lwq.site.lanternless_crossing]
summon marker ~ ~ ~ {Tags:["lwq.site","lwq.site.lanternless_crossing"]}
tellraw @s [{"text":"Landmark armed: ","color":"green"},{"text":"The Lanternless Crossing","color":"gold"},{"text":" (radius 52)","color":"gray"}]
