# Stand at the centre of Ironspine Mine Gate and run this once (op). Re-running moves the marker here.
kill @e[type=marker,tag=lwq.site.ironspine_mine_gate]
summon marker ~ ~ ~ {Tags:["lwq.site","lwq.site.ironspine_mine_gate"]}
tellraw @s [{"text":"Landmark armed: ","color":"green"},{"text":"Ironspine Mine Gate","color":"gold"},{"text":" (radius 56)","color":"gray"}]
