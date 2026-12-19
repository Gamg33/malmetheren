# Stand at the centre of The Bell Beneath the Mire and run this once (op). Re-running moves the marker here.
kill @e[type=marker,tag=lwq.site.bell_beneath_the_mire]
summon marker ~ ~ ~ {Tags:["lwq.site","lwq.site.bell_beneath_the_mire"]}
tellraw @s [{"text":"Landmark armed: ","color":"green"},{"text":"The Bell Beneath the Mire","color":"gold"},{"text":" (radius 40)","color":"gray"}]
