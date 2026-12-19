# Stand at the centre of Cinderforge Hall and run this once (op). Re-running moves the marker here.
kill @e[type=marker,tag=lwq.site.cinderforge_hall]
summon marker ~ ~ ~ {Tags:["lwq.site","lwq.site.cinderforge_hall"]}
tellraw @s [{"text":"Landmark armed: ","color":"green"},{"text":"Cinderforge Hall","color":"gold"},{"text":" (radius 36)","color":"gray"}]
