# Stand at the centre of The Wreck of Starling and run this once (op). Re-running moves the marker here.
kill @e[type=marker,tag=lwq.site.wreck_of_starling]
summon marker ~ ~ ~ {Tags:["lwq.site","lwq.site.wreck_of_starling"]}
tellraw @s [{"text":"Landmark armed: ","color":"green"},{"text":"The Wreck of Starling","color":"gold"},{"text":" (radius 40)","color":"gray"}]
