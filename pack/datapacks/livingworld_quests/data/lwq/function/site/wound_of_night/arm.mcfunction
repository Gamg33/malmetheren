# Stand at the centre of The Wound of Night and run this once (op). Re-running moves the marker here.
kill @e[type=marker,tag=lwq.site.wound_of_night]
summon marker ~ ~ ~ {Tags:["lwq.site","lwq.site.wound_of_night"]}
tellraw @s [{"text":"Landmark armed: ","color":"green"},{"text":"The Wound of Night","color":"gold"},{"text":" (radius 40)","color":"gray"}]
