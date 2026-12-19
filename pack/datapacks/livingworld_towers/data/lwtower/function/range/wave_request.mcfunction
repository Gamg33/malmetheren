execute unless score #rbuilt lwt.data matches 1 run return run tellraw @s ["",{"text":"[Towers] ","color":"aqua"},{"text":"The range is not built yet. An operator runs /function lwtower:setup","color":"red"}]
execute store result score #n lwt.tmp if entity @e[tag=lwt.foe]
execute if score #n lwt.tmp matches 20.. run return run tellraw @s ["",{"text":"[Towers] ","color":"aqua"},{"text":"Too many foes on the range already. Clear them first.","color":"red"}]
function lwtower:range/wave
tellraw @a[tag=lwt.inrange] ["",{"text":"[Towers] ","color":"aqua"},{"selector":"@s"}," sent a test wave down the lane!"]
