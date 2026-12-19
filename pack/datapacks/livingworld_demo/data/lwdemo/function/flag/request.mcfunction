scoreboard players set @s lwd.flag 0
execute unless score #flag lwd.data matches 0 run tellraw @s ["",{"text":"[Hall] ","color":"gold"},{"text":"The Banner is not on its pedestal.","color":"red"}]
execute unless score #flag lwd.data matches 0 run return 0
execute unless entity @s[x=-4,y=-63,z=-4,dx=8,dy=8,dz=8] run tellraw @s ["",{"text":"[Hall] ","color":"gold"},{"text":"Stand at the pedestal to raise the Banner.","color":"red"}]
execute unless entity @s[x=-4,y=-63,z=-4,dx=8,dy=8,dz=8] run return 0
execute if score @s lwd.class matches 0 run tellraw @s ["",{"text":"[Hall] ","color":"gold"},{"text":"Only one who has chosen a calling may bear the Banner.","color":"red"}]
execute if score @s lwd.class matches 0 run return 0
setblock 0 -59 0 minecraft:air
execute unless items entity @s armor.head * run item replace entity @s armor.head with minecraft:white_banner[minecraft:custom_data={lwd_flag:1b},minecraft:item_name='{"text":"Banner of Beginnings","color":"gold"}',minecraft:rarity="epic",minecraft:banner_patterns=[{pattern:"minecraft:cross",color:"red"},{pattern:"minecraft:border",color:"yellow"}],minecraft:lore=['{"text":"Carry it to the Threshold altar.","color":"gray"}']]
execute unless items entity @s armor.head *[minecraft:custom_data={lwd_flag:1b}] run give @s minecraft:white_banner[minecraft:custom_data={lwd_flag:1b},minecraft:item_name='{"text":"Banner of Beginnings","color":"gold"}',minecraft:rarity="epic",minecraft:banner_patterns=[{pattern:"minecraft:cross",color:"red"},{pattern:"minecraft:border",color:"yellow"}],minecraft:lore=['{"text":"Carry it to the Threshold altar.","color":"gray"}']]
scoreboard players set #flag lwd.data 1
scoreboard players set #ambush lwd.data 0
playsound minecraft:item.armor.equip_leather player @a ~ ~ ~ 1 0.7
tellraw @a ["",{"text":"[Hall] ","color":"gold"},{"selector":"@s"},{"text":" has raised the Banner of Beginnings! ","color":"yellow"},"Escort them north along the road to the Threshold altar."]
title @a times 10 50 15
title @a subtitle {"text":"Escort the bearer to the Threshold","color":"gray"}
title @a title {"text":"The Banner is raised","color":"gold"}
