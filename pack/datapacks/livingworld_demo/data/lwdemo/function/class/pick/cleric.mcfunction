execute if score @s lwd.class matches 1.. run tellraw @s ["",{"text":"[Hall] ","color":"gold"},"You already follow a calling. Use ",{"text":"[Change Calling]","color":"aqua","clickEvent":{"action":"run_command","value":"/trigger lwd.menu set 4"}}," first."]
execute if score @s lwd.class matches 1.. run return 0
scoreboard players set @s lwd.class 3
tag @s add lwd.c.cleric
attribute @s minecraft:generic.max_health modifier add lwdemo:class_passive 2 add_value
give @s minecraft:carrot_on_a_stick[minecraft:custom_data={lwd_sigil:1b},minecraft:item_name='{"text":"Cleric Sigil: Ward Circle","color":"yellow"}',minecraft:lore=['{"text":"Right-click (main or off hand). 20s cooldown.","color":"gray"}'],minecraft:unbreakable={show_in_tooltip:false},minecraft:enchantment_glint_override=true]
scoreboard players set @s lwd.cd 0
title @s title {"text":"Cleric","color":"yellow","bold":true}
title @s subtitle {"text":"Healer","color":"gray"}
playsound minecraft:block.beacon.power_select player @s ~ ~ ~ 1 1.2
tellraw @a ["",{"text":"[Hall] ","color":"gold"},{"selector":"@s"}," has chosen the path of the ",{"text":"Cleric","color":"yellow","bold":true},"."]
tellraw @s ["",{"text":"[Hall] ","color":"gold"},"Your Sigil grants Ward Circle: Heal allies within 8 blocks; undead nearby are seared."]
execute unless score @s lwd.q1 matches 1 run function lwdemo:quest/complete/1
