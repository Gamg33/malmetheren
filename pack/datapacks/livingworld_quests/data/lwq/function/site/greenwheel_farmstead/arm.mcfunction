# Stand at the centre of Greenwheel Farmstead and run this once (op). Re-running moves the marker here.
kill @e[type=marker,tag=lwq.site.greenwheel_farmstead]
summon marker ~ ~ ~ {Tags:["lwq.site","lwq.site.greenwheel_farmstead"]}
tellraw @s [{"text":"Landmark armed: ","color":"green"},{"text":"Greenwheel Farmstead","color":"gold"},{"text":" (radius 44)","color":"gray"}]
