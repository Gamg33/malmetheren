scoreboard players add #wave lwd.data 1
scoreboard players set #phase lwd.data 2
tag @a remove lwd.ready
execute if score #wave lwd.data matches 1 run function lwdemo:trial/wave/1
execute if score #wave lwd.data matches 2 run function lwdemo:trial/wave/2
execute if score #wave lwd.data matches 3 run function lwdemo:trial/wave/3
# Scale with party size: one extra zombie per extra participant (cap 4).
execute store result score #n lwd.tmp if entity @a[tag=lwd.trial_p]
execute if score #n lwd.tmp matches 2.. run function lwdemo:trial/spawn/zombie {x:-20,z:-110}
execute if score #n lwd.tmp matches 3.. run function lwdemo:trial/spawn/zombie {x:20,z:-110}
execute if score #n lwd.tmp matches 4.. run function lwdemo:trial/spawn/zombie {x:0,z:-132}
execute if score #n lwd.tmp matches 5.. run function lwdemo:trial/spawn/zombie {x:-20,z:-110}
execute store result score #m lwd.tmp if entity @e[tag=lwd.siege]
bossbar set lwdemo:ward name [{"text":"Banner Ward - wave ","color":"gold"},{"score":{"name":"#wave","objective":"lwd.data"},"color":"gold"},{"text":"/3","color":"gold"}]
tellraw @a[tag=lwd.trial_p] ["",{"text":"[Hall] ","color":"gold"},{"text":"Wave ","color":"red"},{"score":{"name":"#wave","objective":"lwd.data"},"color":"red"},{"text":" of 3: ","color":"red"},{"score":{"name":"#m","objective":"lwd.tmp"}}," foes approach!"]
playsound minecraft:event.raid.horn master @a[tag=lwd.trial_p] ~ ~ ~ 4 1.2
