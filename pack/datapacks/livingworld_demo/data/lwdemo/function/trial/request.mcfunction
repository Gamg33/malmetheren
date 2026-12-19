execute if score @s lwd.trial matches 2 run function lwdemo:trial/ready
execute if score @s lwd.trial matches 2 run return run scoreboard players set @s lwd.trial 0
scoreboard players set @s lwd.trial 0
execute unless score #flag lwd.data matches 3 run tellraw @s ["",{"text":"[Hall] ","color":"gold"},{"text":"The Banner must be planted at the Threshold first.","color":"red"}]
execute unless score #flag lwd.data matches 3 run return 0
execute if score #trial lwd.data matches 1 run tellraw @s ["",{"text":"[Hall] ","color":"gold"},{"text":"The Trial is already under way!","color":"red"}]
execute if score #trial lwd.data matches 1 run return 0
execute unless entity @s[x=-10,y=61,z=-120,dx=20,dy=20,dz=20] run tellraw @s ["",{"text":"[Hall] ","color":"gold"},{"text":"Stand at the altar to begin the Trial.","color":"red"}]
execute unless entity @s[x=-10,y=61,z=-120,dx=20,dy=20,dz=20] run return 0
function lwdemo:trial/start
