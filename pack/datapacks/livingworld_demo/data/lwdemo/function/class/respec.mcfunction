execute if score @s lwd.class matches 0 run tellraw @s ["",{"text":"[Hall] ","color":"gold"},"You have no calling yet. Click a shrine sign to choose one."]
execute if score @s lwd.class matches 0 run return 0
execute if score @s lwd.respecs matches 1.. unless score @s lwd.marks matches 25.. run tellraw @s ["",{"text":"[Hall] ","color":"gold"},{"text":"Changing your calling again costs 25 Marks.","color":"red"}]
execute if score @s lwd.respecs matches 1.. unless score @s lwd.marks matches 25.. run return 0
execute if score @s lwd.respecs matches 1.. run scoreboard players remove @s lwd.marks 25
scoreboard players add @s lwd.respecs 1
scoreboard players set @s lwd.class 0
tag @s remove lwd.c.fighter
tag @s remove lwd.c.wizard
tag @s remove lwd.c.cleric
tag @s remove lwd.c.rogue
tag @s remove lwd.c.barbarian
tag @s remove lwd.c.bard
tag @s remove lwd.c.druid
tag @s remove lwd.c.monk
tag @s remove lwd.c.paladin
tag @s remove lwd.c.ranger
tag @s remove lwd.c.sorcerer
tag @s remove lwd.c.warlock
attribute @s minecraft:generic.armor modifier remove lwdemo:class_passive
attribute @s minecraft:generic.attack_speed modifier remove lwdemo:class_passive
attribute @s minecraft:generic.max_health modifier remove lwdemo:class_passive
attribute @s minecraft:generic.movement_speed modifier remove lwdemo:class_passive
clear @s minecraft:carrot_on_a_stick[minecraft:custom_data={lwd_sigil:1b}]
tellraw @s ["",{"text":"[Hall] ","color":"gold"},"Your calling is cleared. Click any shrine to choose again. ",{"text":"(Further changes cost 25 Marks.)","color":"gray"}]
