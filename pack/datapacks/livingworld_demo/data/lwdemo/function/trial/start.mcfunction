scoreboard players set #trial lwd.data 1
scoreboard players set #wave lwd.data 0
scoreboard players set #ward lwd.data 20
scoreboard players set #cool lwd.data 200
scoreboard players set #idle lwd.data 0
tag @a remove lwd.trial_p
execute positioned 0 -60 -110 run tag @a[distance=..48] add lwd.trial_p
kill @e[tag=lwd.keeper]
summon minecraft:villager 0.5 -60 -112.5 {Tags:["lwd.keeper"],NoAI:1b,Silent:1b,PersistenceRequired:1b,CustomName:'{"text":"Banner Keeper","color":"gold"}',CustomNameVisible:1b,VillagerData:{type:"minecraft:plains",profession:"minecraft:cleric",level:5},Offers:{Recipes:[]},active_effects:[{id:"minecraft:resistance",amplifier:4b,duration:-1,show_particles:0b}]}
bossbar set lwdemo:ward value 20
bossbar set lwdemo:ward players @a[tag=lwd.trial_p]
bossbar set lwdemo:ward visible true
bossbar set lwdemo:ward name {"text":"Banner Ward - first wave in 10 s","color":"gold"}
tellraw @a[tag=lwd.trial_p] ["",{"text":"[Hall] ","color":"gold"},{"text":"The Trial of the Banner begins! ","color":"red","bold":true},"Three waves will come for the Banner Keeper. Each foe that reaches the altar cracks the Ward. Hold the line!"]
playsound minecraft:event.raid.horn master @a[tag=lwd.trial_p] ~ ~ ~ 4 1
