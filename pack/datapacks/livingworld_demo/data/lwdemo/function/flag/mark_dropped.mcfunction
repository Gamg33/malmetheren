tag @s add lwd.flag_item
data merge entity @s {Glowing:1b,Invulnerable:1b,Age:-32768s}
scoreboard players set #flag lwd.data 2
tellraw @a ["",{"text":"[Hall] ","color":"gold"},{"text":"The Banner has fallen! Pick it up to carry it on.","color":"yellow"}]
