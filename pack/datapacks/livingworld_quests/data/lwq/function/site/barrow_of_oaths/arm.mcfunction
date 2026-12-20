# Stand at the centre of The Barrow of Oaths and run this once (op). Re-running moves the marker here.
kill @e[type=marker,tag=lwq.site.barrow_of_oaths]
summon marker ~ ~ ~ {Tags:["lwq.site","lwq.site.barrow_of_oaths"]}
tellraw @s [{"text":"Landmark armed: ","color":"green"},{"text":"The Barrow of Oaths","color":"gold"},{"text":" (radius 28)","color":"gray"}]
