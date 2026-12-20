# Stand at the centre of The War Room and run this once (op). Re-running moves the marker here.
kill @e[type=marker,tag=lwq.site.war_room]
summon marker ~ ~ ~ {Tags:["lwq.site","lwq.site.war_room"]}
tellraw @s [{"text":"Landmark armed: ","color":"green"},{"text":"The War Room","color":"gold"},{"text":" (radius 16)","color":"gray"}]
