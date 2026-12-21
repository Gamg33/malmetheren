scoreboard players set #ambush lwd.data 1
tellraw @a ["",{"text":"[Hall] ","color":"gold"},{"text":"Raiders burst from the roadside to seize the Banner!","color":"red"}]
playsound minecraft:event.raid.horn master @a ~ ~ ~ 4 1
function lwdemo:trial/spawn/zombie {x:-10,z:-78}
function lwdemo:trial/spawn/zombie {x:10,z:-78}
function lwdemo:trial/spawn/zombie {x:-12,z:-66}
function lwdemo:trial/spawn/zombie {x:12,z:-66}
function lwdemo:trial/spawn/skeleton {x:-8,z:-80}
function lwdemo:trial/spawn/skeleton {x:8,z:-80}
tag @e[tag=lwd.siege] add lwd.ambusher
tag @e[tag=lwd.ambusher] remove lwd.siege
