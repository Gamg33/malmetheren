# Stand at the centre of Deepwheel Excavator and run this once (op). Re-running moves the marker here.
kill @e[type=marker,tag=lwq.site.deepwheel_excavator]
summon marker ~ ~ ~ {Tags:["lwq.site","lwq.site.deepwheel_excavator"]}
tellraw @s [{"text":"Landmark armed: ","color":"green"},{"text":"Deepwheel Excavator","color":"gold"},{"text":" (radius 32)","color":"gray"}]
