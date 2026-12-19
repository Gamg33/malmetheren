# Copies the tower's stats into fake players on lwt.tmp (#type #lvl #hp #maxhp #spent #upcost #refund #owner).
scoreboard players operation #type lwt.tmp = @s lwt.type
scoreboard players operation #lvl lwt.tmp = @s lwt.lvl
scoreboard players operation #hp lwt.tmp = @s lwt.hp
scoreboard players operation #maxhp lwt.tmp = @s lwt.maxhp
scoreboard players operation #spent lwt.tmp = @s lwt.spent
scoreboard players operation #owner lwt.tmp = @s lwt.owner
scoreboard players set #upcost lwt.tmp 0
execute if score @s lwt.type matches 1 if score @s lwt.lvl matches 1 run scoreboard players set #upcost lwt.tmp 20
execute if score @s lwt.type matches 1 if score @s lwt.lvl matches 2 run scoreboard players set #upcost lwt.tmp 40
execute if score @s lwt.type matches 2 if score @s lwt.lvl matches 1 run scoreboard players set #upcost lwt.tmp 15
execute if score @s lwt.type matches 2 if score @s lwt.lvl matches 2 run scoreboard players set #upcost lwt.tmp 30
execute if score @s lwt.type matches 3 if score @s lwt.lvl matches 1 run scoreboard players set #upcost lwt.tmp 25
execute if score @s lwt.type matches 3 if score @s lwt.lvl matches 2 run scoreboard players set #upcost lwt.tmp 50
execute if score @s lwt.type matches 4 if score @s lwt.lvl matches 1 run scoreboard players set #upcost lwt.tmp 20
execute if score @s lwt.type matches 4 if score @s lwt.lvl matches 2 run scoreboard players set #upcost lwt.tmp 40
execute if score @s lwt.type matches 5 if score @s lwt.lvl matches 1 run scoreboard players set #upcost lwt.tmp 30
execute if score @s lwt.type matches 5 if score @s lwt.lvl matches 2 run scoreboard players set #upcost lwt.tmp 60
execute if score @s lwt.type matches 6 if score @s lwt.lvl matches 1 run scoreboard players set #upcost lwt.tmp 15
execute if score @s lwt.type matches 6 if score @s lwt.lvl matches 2 run scoreboard players set #upcost lwt.tmp 30
execute if score @s lwt.type matches 7 if score @s lwt.lvl matches 1 run scoreboard players set #upcost lwt.tmp 40
execute if score @s lwt.type matches 7 if score @s lwt.lvl matches 2 run scoreboard players set #upcost lwt.tmp 80
execute if score #free lwt.data matches 1 run scoreboard players set #upcost lwt.tmp 0
execute if entity @s[tag=lwt.free] run scoreboard players set #upcost lwt.tmp 0
scoreboard players set #pct lwt.tmp 75
execute if score #trial lwd.data matches 1 run scoreboard players set #pct lwt.tmp 50
scoreboard players operation #refund lwt.tmp = #spent lwt.tmp
scoreboard players operation #refund lwt.tmp *= #pct lwt.tmp
scoreboard players operation #refund lwt.tmp /= #100 lwt.data
