# Stand at the centre of Stonebridge Exchange and run this once (op). Re-running moves the marker here.
kill @e[type=marker,tag=lwq.site.stonebridge_exchange]
summon marker ~ ~ ~ {Tags:["lwq.site","lwq.site.stonebridge_exchange"]}
tellraw @s [{"text":"Landmark armed: ","color":"green"},{"text":"Stonebridge Exchange","color":"gold"},{"text":" (radius 44)","color":"gray"}]
