tag @s remove lwt.new
scoreboard players operation @s lwt.type = #type lwt.tmp
scoreboard players set @s lwt.lvl 1
scoreboard players operation @s lwt.id = #nextid lwt.data
scoreboard players operation @s lwt.owner = #owner lwt.tmp
scoreboard players operation @s lwt.spent = #price lwt.tmp
scoreboard players set @s lwt.cd 20
function lwtower:tower/set_maxhp
scoreboard players operation @s lwt.hp = @s lwt.maxhp
function lwtower:tower/visual
particle minecraft:cloud ~ ~1 ~ 1 1 1 0.02 30
