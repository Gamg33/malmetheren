# Stand at the centre of Frostwatch Observatory and run this once (op). Re-running moves the marker here.
kill @e[type=marker,tag=lwq.site.frostwatch_observatory]
summon marker ~ ~ ~ {Tags:["lwq.site","lwq.site.frostwatch_observatory"]}
tellraw @s [{"text":"Landmark armed: ","color":"green"},{"text":"Frostwatch Observatory","color":"gold"},{"text":" (radius 36)","color":"gray"}]
