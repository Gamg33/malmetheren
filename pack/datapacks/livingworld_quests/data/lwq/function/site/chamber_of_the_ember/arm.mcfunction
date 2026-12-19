# Stand at the centre of Chamber of the Ember and run this once (op). Re-running moves the marker here.
kill @e[type=marker,tag=lwq.site.chamber_of_the_ember]
summon marker ~ ~ ~ {Tags:["lwq.site","lwq.site.chamber_of_the_ember"]}
tellraw @s [{"text":"Landmark armed: ","color":"green"},{"text":"Chamber of the Ember","color":"gold"},{"text":" (radius 28)","color":"gray"}]
