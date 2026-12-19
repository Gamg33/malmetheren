# #price lwt.tmp = cost of building #type; 0 on a free pad (test range) or when #free is on.
execute if score #type lwt.tmp matches 1 run scoreboard players set #price lwt.tmp 20
execute if score #type lwt.tmp matches 2 run scoreboard players set #price lwt.tmp 15
execute if score #type lwt.tmp matches 3 run scoreboard players set #price lwt.tmp 25
execute if score #type lwt.tmp matches 4 run scoreboard players set #price lwt.tmp 20
execute if score #type lwt.tmp matches 5 run scoreboard players set #price lwt.tmp 30
execute if score #type lwt.tmp matches 6 run scoreboard players set #price lwt.tmp 15
execute if score #type lwt.tmp matches 7 run scoreboard players set #price lwt.tmp 40
execute if score #free lwt.data matches 1 run scoreboard players set #price lwt.tmp 0
execute if entity @e[type=minecraft:marker,tag=lwt.padlike,tag=lwt.free,tag=!lwt.occupied,distance=..2.2] run scoreboard players set #price lwt.tmp 0
