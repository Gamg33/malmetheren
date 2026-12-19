execute if score #wave lwd.data matches 3.. run function lwdemo:trial/victory
execute if score #wave lwd.data matches 3.. run return 0
execute if score #cool lwd.data matches 200 if score #wave lwd.data matches 1.. run tellraw @a[tag=lwd.trial_p] ["",{"text":"[Hall] ","color":"gold"},{"text":"Wave cleared! The next wave comes in 10 seconds.","color":"green"}]
execute if score #cool lwd.data matches 200 if score #wave lwd.data matches 1.. run bossbar set lwdemo:ward name {"text":"Banner Ward - next wave in 10 s","color":"gold"}
scoreboard players remove #cool lwd.data 1
execute if score #cool lwd.data matches ..0 run function lwdemo:trial/next_wave
