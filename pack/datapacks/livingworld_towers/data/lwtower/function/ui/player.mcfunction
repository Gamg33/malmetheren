# Every 10 ticks per player: show a menu once when stepping up to a tower or an empty pad, plus a status line.
scoreboard players set #near lwt.tmp 0
execute as @e[type=minecraft:marker,tag=lwt.tower,distance=..3,sort=nearest,limit=1] run scoreboard players operation #near lwt.tmp = @s lwt.id
execute if score #near lwt.tmp matches 0 if entity @e[type=minecraft:marker,tag=lwt.padlike,tag=!lwt.occupied,distance=..2.2] run scoreboard players set #near lwt.tmp -1
execute unless score @s lwt.near = #near lwt.tmp unless score #near lwt.tmp matches 0 run function lwtower:ui/menu
scoreboard players operation @s lwt.near = #near lwt.tmp
execute if score #near lwt.tmp matches 1.. run function lwtower:ui/status
execute if score #near lwt.tmp matches -1 run title @s actionbar [{"text":"Build pad ","color":"aqua","bold":true},{"text":"- choose a tower in chat, or ","color":"gray"},{"text":"/trigger lwt.act set 1","color":"white"}]
