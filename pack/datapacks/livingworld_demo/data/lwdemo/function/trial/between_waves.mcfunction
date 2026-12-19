execute if score #wave lwd.data matches 3.. run function lwdemo:trial/victory
execute if score #wave lwd.data matches 3.. run return 0
execute if score #phase lwd.data matches 2 run tellraw @a[tag=lwd.trial_p] ["",{"text":"[Hall] ","color":"gold"},{"text":"Wave cleared!","color":"green"}]
execute if score #phase lwd.data matches 2 run function lwdemo:trial/build_phase
scoreboard players remove #cool lwd.data 1
scoreboard players operation #s lwd.tmp = #cool lwd.data
scoreboard players set #20 lwd.data 20
scoreboard players operation #r lwd.tmp = #cool lwd.data
scoreboard players operation #r lwd.tmp %= #20 lwd.data
scoreboard players operation #s lwd.tmp /= #20 lwd.data
execute if score #r lwd.tmp matches 0 run bossbar set lwdemo:ward name [{"text":"Build phase - wave ","color":"aqua"},{"score":{"name":"#wave","objective":"lwd.data"},"color":"aqua"},{"text":" cleared, next in ","color":"aqua"},{"score":{"name":"#s","objective":"lwd.tmp"},"color":"white"},{"text":" s","color":"aqua"}]
execute if score #cool lwd.data matches ..0 run function lwdemo:trial/next_wave
