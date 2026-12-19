# Idempotent: only from state 1.
execute unless score #flag lwd.data matches 1 run return 0
clear @a *[minecraft:custom_data={lwd_flag:1b}]
setblock 0 -59 -110 minecraft:white_banner[rotation=0]{patterns:[{pattern:"minecraft:cross",color:"red"},{pattern:"minecraft:border",color:"yellow"}],CustomName:'{"text":"Banner of Beginnings"}'}
scoreboard players set #flag lwd.data 3
execute as @a[tag=lwd.carrier] run scoreboard players add @s lwd.marks 10
tellraw @a ["",{"text":"[Hall] ","color":"gold"},{"selector":"@a[tag=lwd.carrier]"},{"text":" planted the Banner at the Threshold. The campaign has begun!","color":"gold","bold":true}]
title @a times 10 70 20
title @a subtitle {"text":"The road beyond the Threshold is open","color":"gray"}
title @a title {"text":"The Campaign Begins","color":"gold","bold":true}
playsound minecraft:ui.toast.challenge_complete master @a ~ ~ ~ 1 1
summon minecraft:firework_rocket -3 -59 -113 {LifeTime:30,FireworksItem:{id:"minecraft:firework_rocket",count:1,components:{"minecraft:fireworks":{flight_duration:1b,explosions:[{shape:"large_ball",colors:[I;16766720,16711680],has_twinkle:1b}]}}}}
summon minecraft:firework_rocket 3 -59 -113 {LifeTime:30,FireworksItem:{id:"minecraft:firework_rocket",count:1,components:{"minecraft:fireworks":{flight_duration:1b,explosions:[{shape:"large_ball",colors:[I;16766720,16711680],has_twinkle:1b}]}}}}
summon minecraft:firework_rocket 0 -59 -107 {LifeTime:30,FireworksItem:{id:"minecraft:firework_rocket",count:1,components:{"minecraft:fireworks":{flight_duration:1b,explosions:[{shape:"large_ball",colors:[I;16766720,16711680],has_twinkle:1b}]}}}}
execute as @a unless score @s lwd.q6 matches 1 run function lwdemo:quest/complete/6
tellraw @a ["",{"text":"[Hall] ","color":"gold"},"When you are ready, the party may take the ",{"text":"Trial of the Banner","color":"gold"},": click the sign on the altar. It is optional and only runs while you are here.",{"text":" [Begin Trial]","color":"red","clickEvent":{"action":"run_command","value":"/trigger lwd.trial set 1"}}]
