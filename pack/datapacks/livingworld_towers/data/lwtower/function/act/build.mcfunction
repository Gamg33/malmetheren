# Run as a player standing on an empty pad, with lwt.build = tower type.
scoreboard players operation #type lwt.tmp = @s lwt.build
scoreboard players set @s lwt.build 0
execute unless score #type lwt.tmp matches 1..7 run return fail
execute unless score @s lwd.marks matches -2147483648.. run scoreboard players set @s lwd.marks 0
execute unless entity @e[type=minecraft:marker,tag=lwt.padlike,tag=!lwt.occupied,distance=..2.2] run return run tellraw @s ["",{"text":"[Towers] ","color":"aqua"},{"text":"Stand on an empty build pad to build a tower.","color":"red"}]
execute store result score #ok lwt.tmp run function lwtower:gate/build_phase
execute if score #ok lwt.tmp matches 0 run return run tellraw @s ["",{"text":"[Towers] ","color":"aqua"},{"text":"The wave is on! Towers can only be built during the build phase.","color":"red"}]
execute if score #towers lwt.data >= #cap lwt.data run return run tellraw @s ["",{"text":"[Towers] ","color":"aqua"},{"text":"The tower limit (16) is reached. Sell one first.","color":"red"}]
function lwtower:gate/price
execute if score @s lwd.marks < #price lwt.tmp run return run tellraw @s ["",{"text":"[Towers] ","color":"aqua"},{"text":"Not enough Marks: this tower costs ","color":"red"},{"score":{"name":"#price","objective":"lwt.tmp"},"color":"gold"},{"text":".","color":"red"}]
scoreboard players operation @s lwd.marks -= #price lwt.tmp
scoreboard players operation #owner lwt.tmp = @s lwt.pid
execute as @e[type=minecraft:marker,tag=lwt.padlike,tag=!lwt.occupied,distance=..2.2,sort=nearest,limit=1] at @s run function lwtower:tower/create
playsound minecraft:block.anvil.use block @a[distance=..16] ~ ~ ~ 0.8 1.2
execute if score #type lwt.tmp matches 1 run tellraw @s ["",{"text":"[Towers] ","color":"aqua"},"Built a ",{"text":"Ballista","color":"gold"}," for ",{"score":{"name":"#price","objective":"lwt.tmp"},"color":"gold"}," Marks. ",{"text":"[Tower menu]","color":"aqua","clickEvent":{"action":"run_command","value":"/trigger lwt.act set 1"}}]
execute if score #type lwt.tmp matches 2 run tellraw @s ["",{"text":"[Towers] ","color":"aqua"},"Built a ",{"text":"Repeater","color":"yellow"}," for ",{"score":{"name":"#price","objective":"lwt.tmp"},"color":"gold"}," Marks. ",{"text":"[Tower menu]","color":"aqua","clickEvent":{"action":"run_command","value":"/trigger lwt.act set 1"}}]
execute if score #type lwt.tmp matches 3 run tellraw @s ["",{"text":"[Towers] ","color":"aqua"},"Built a ",{"text":"Arcane Obelisk","color":"light_purple"}," for ",{"score":{"name":"#price","objective":"lwt.tmp"},"color":"gold"}," Marks. ",{"text":"[Tower menu]","color":"aqua","clickEvent":{"action":"run_command","value":"/trigger lwt.act set 1"}}]
execute if score #type lwt.tmp matches 4 run tellraw @s ["",{"text":"[Towers] ","color":"aqua"},"Built a ",{"text":"Flak Lantern","color":"red"}," for ",{"score":{"name":"#price","objective":"lwt.tmp"},"color":"gold"}," Marks. ",{"text":"[Tower menu]","color":"aqua","clickEvent":{"action":"run_command","value":"/trigger lwt.act set 1"}}]
execute if score #type lwt.tmp matches 5 run tellraw @s ["",{"text":"[Towers] ","color":"aqua"},"Built a ",{"text":"Ward Pylon","color":"aqua"}," for ",{"score":{"name":"#price","objective":"lwt.tmp"},"color":"gold"}," Marks. ",{"text":"[Tower menu]","color":"aqua","clickEvent":{"action":"run_command","value":"/trigger lwt.act set 1"}}]
execute if score #type lwt.tmp matches 6 run tellraw @s ["",{"text":"[Towers] ","color":"aqua"},"Built a ",{"text":"Watchtower","color":"green"}," for ",{"score":{"name":"#price","objective":"lwt.tmp"},"color":"gold"}," Marks. ",{"text":"[Tower menu]","color":"aqua","clickEvent":{"action":"run_command","value":"/trigger lwt.act set 1"}}]
execute if score #type lwt.tmp matches 7 run tellraw @s ["",{"text":"[Towers] ","color":"aqua"},"Built a ",{"text":"Heavy Cannon","color":"dark_red"}," for ",{"score":{"name":"#price","objective":"lwt.tmp"},"color":"gold"}," Marks. ",{"text":"[Tower menu]","color":"aqua","clickEvent":{"action":"run_command","value":"/trigger lwt.act set 1"}}]
