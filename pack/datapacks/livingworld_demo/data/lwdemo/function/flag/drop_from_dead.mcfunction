clear @s *[minecraft:custom_data={lwd_flag:1b}]
summon minecraft:item ~ ~1 ~ {Tags:["lwd.flag_item"],Glowing:1b,Invulnerable:1b,Age:-32768s,PickupDelay:40s,Item:{id:"minecraft:white_banner",count:1}}
item replace entity @e[type=minecraft:item,tag=lwd.flag_item,limit=1,sort=nearest] contents with minecraft:white_banner[minecraft:custom_data={lwd_flag:1b},minecraft:item_name='{"text":"Banner of Beginnings","color":"gold"}',minecraft:rarity="epic",minecraft:banner_patterns=[{pattern:"minecraft:cross",color:"red"},{pattern:"minecraft:border",color:"yellow"}],minecraft:lore=['{"text":"Carry it to the Threshold altar.","color":"gray"}']]
scoreboard players set #flag lwd.data 2
tellraw @a ["",{"text":"[Hall] ","color":"gold"},{"selector":"@s"},{"text":" fell; the Banner lies where they fell. Recover it!","color":"yellow"}]
