# Stand at the centre of Saltwind Skyport and run this once (op). Re-running moves the marker here.
kill @e[type=marker,tag=lwq.site.saltwind_skyport]
summon marker ~ ~ ~ {Tags:["lwq.site","lwq.site.saltwind_skyport"]}
tellraw @s [{"text":"Landmark armed: ","color":"green"},{"text":"Saltwind Skyport","color":"gold"},{"text":" (radius 72)","color":"gray"}]
