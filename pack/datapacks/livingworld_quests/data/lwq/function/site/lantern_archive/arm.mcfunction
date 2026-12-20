# Stand at the centre of The Lantern Archive and run this once (op). Re-running moves the marker here.
kill @e[type=marker,tag=lwq.site.lantern_archive]
summon marker ~ ~ ~ {Tags:["lwq.site","lwq.site.lantern_archive"]}
tellraw @s [{"text":"Landmark armed: ","color":"green"},{"text":"The Lantern Archive","color":"gold"},{"text":" (radius 32)","color":"gray"}]
