# Stand at the centre of The Citadel of Dawn and run this once (op). Re-running moves the marker here.
kill @e[type=marker,tag=lwq.site.citadel_of_dawn]
summon marker ~ ~ ~ {Tags:["lwq.site","lwq.site.citadel_of_dawn"]}
tellraw @s [{"text":"Landmark armed: ","color":"green"},{"text":"The Citadel of Dawn","color":"gold"},{"text":" (radius 96)","color":"gray"}]
