execute unless entity @s[x=-16,y=-64,z=-30,dx=32,dy=20,dz=60] run tellraw @s ["",{"text":"[Hall] ","color":"gold"},{"text":"Choose your class at the shrines inside the Hall.","color":"red"}]
execute if score @s lwd.pick matches 1 if entity @s[x=-16,y=-64,z=-30,dx=32,dy=20,dz=60] run function lwdemo:class/pick/fighter
execute if score @s lwd.pick matches 2 if entity @s[x=-16,y=-64,z=-30,dx=32,dy=20,dz=60] run function lwdemo:class/pick/wizard
execute if score @s lwd.pick matches 3 if entity @s[x=-16,y=-64,z=-30,dx=32,dy=20,dz=60] run function lwdemo:class/pick/cleric
execute if score @s lwd.pick matches 4 if entity @s[x=-16,y=-64,z=-30,dx=32,dy=20,dz=60] run function lwdemo:class/pick/rogue
execute if score @s lwd.pick matches 5 if entity @s[x=-16,y=-64,z=-30,dx=32,dy=20,dz=60] run function lwdemo:class/pick/barbarian
execute if score @s lwd.pick matches 6 if entity @s[x=-16,y=-64,z=-30,dx=32,dy=20,dz=60] run function lwdemo:class/pick/bard
execute if score @s lwd.pick matches 7 if entity @s[x=-16,y=-64,z=-30,dx=32,dy=20,dz=60] run function lwdemo:class/pick/druid
execute if score @s lwd.pick matches 8 if entity @s[x=-16,y=-64,z=-30,dx=32,dy=20,dz=60] run function lwdemo:class/pick/monk
execute if score @s lwd.pick matches 9 if entity @s[x=-16,y=-64,z=-30,dx=32,dy=20,dz=60] run function lwdemo:class/pick/paladin
execute if score @s lwd.pick matches 10 if entity @s[x=-16,y=-64,z=-30,dx=32,dy=20,dz=60] run function lwdemo:class/pick/ranger
execute if score @s lwd.pick matches 11 if entity @s[x=-16,y=-64,z=-30,dx=32,dy=20,dz=60] run function lwdemo:class/pick/sorcerer
execute if score @s lwd.pick matches 12 if entity @s[x=-16,y=-64,z=-30,dx=32,dy=20,dz=60] run function lwdemo:class/pick/warlock
scoreboard players set @s lwd.pick 0
