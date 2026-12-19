# Stand at the centre of Cathedral of the Rift and run this once (op). Re-running moves the marker here.
kill @e[type=marker,tag=lwq.site.cathedral_of_the_rift]
summon marker ~ ~ ~ {Tags:["lwq.site","lwq.site.cathedral_of_the_rift"]}
tellraw @s [{"text":"Landmark armed: ","color":"green"},{"text":"Cathedral of the Rift","color":"gold"},{"text":" (radius 56)","color":"gray"}]
