execute if score @s lwt.trapcd matches 1.. run return run tellraw @s ["",{"text":"[Towers] ","color":"aqua"},{"text":"Your next trap is not ready yet (one every 45 s).","color":"yellow"}]
execute unless score #trial lwd.data matches 1 unless entity @s[x=270,y=60,z=-60,dx=60,dy=30,dz=120] run return run tellraw @s ["",{"text":"[Towers] ","color":"aqua"},{"text":"Traps only work during the Trial of the Banner or in the tower test range.","color":"red"}]
execute if entity @e[tag=lwd.keeper,distance=..6] run return run tellraw @s ["",{"text":"[Towers] ","color":"aqua"},{"text":"Too close to the Keeper; set traps out on the lanes.","color":"red"}]
execute if entity @e[type=minecraft:marker,tag=lwt.trap,distance=..3] run return run tellraw @s ["",{"text":"[Towers] ","color":"aqua"},{"text":"There is already a trap here.","color":"red"}]
scoreboard players set @s lwt.trapcd 900
summon minecraft:marker ~ ~ ~ {Tags:["lwt.trap","lwt.newtrap"]}
summon minecraft:block_display ~-0.4 ~0.02 ~-0.4 {Tags:["lwt.trapfx","lwt.newtrap"],block_state:{Name:"minecraft:cobweb"},transformation:{left_rotation:[0f,0f,0f,1f],right_rotation:[0f,0f,0f,1f],translation:[0f,0f,0f],scale:[0.8f,0.25f,0.8f]}}
scoreboard players set @e[tag=lwt.newtrap] lwt.life 60
tag @e[tag=lwt.newtrap] remove lwt.newtrap
playsound minecraft:block.chain.place block @a[distance=..16] ~ ~ ~ 1 0.8
tellraw @s ["",{"text":"[Towers] ","color":"aqua"},"Caltrops set: foes that cross them are slowed and hurt for 30 s."]
