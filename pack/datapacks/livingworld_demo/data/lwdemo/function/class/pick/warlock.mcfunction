execute if score @s lwd.class matches 1.. run tellraw @s ["",{"text":"[Hall] ","color":"gold"},"You already follow a calling. Use ",{"text":"[Change Calling]","color":"aqua","clickEvent":{"action":"run_command","value":"/trigger lwd.menu set 4"}}," first."]
execute if score @s lwd.class matches 1.. run return 0
scoreboard players set @s lwd.class 12
tag @s add lwd.c.warlock
give @s minecraft:carrot_on_a_stick[minecraft:custom_data={lwd_sigil:1b},minecraft:item_name='{"text":"Warlock Sigil: Eldritch Siphon","color":"dark_gray"}',minecraft:lore=['{"text":"Right-click (main or off hand). 8s cooldown.","color":"gray"}'],minecraft:unbreakable={show_in_tooltip:false},minecraft:enchantment_glint_override=true]
scoreboard players set @s lwd.cd 0
title @s title {"text":"Warlock","color":"dark_gray","bold":true}
title @s subtitle {"text":"Sustained magic","color":"gray"}
playsound minecraft:block.beacon.power_select player @s ~ ~ ~ 1 1.2
tellraw @a ["",{"text":"[Hall] ","color":"gold"},{"selector":"@s"}," has chosen the path of the ",{"text":"Warlock","color":"dark_gray","bold":true},"."]
tellraw @s ["",{"text":"[Hall] ","color":"gold"},"Your Sigil grants Eldritch Siphon: Drain the nearest enemy within 12 blocks: 5 damage, Wither, and you heal."]
execute unless score @s lwd.q1 matches 1 run function lwdemo:quest/complete/1
