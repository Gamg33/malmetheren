scoreboard players remove @s lwt.cd 2
execute if score @s lwt.cd matches 1.. run return 0
scoreboard players operation #id lwt.tmp = @s lwt.id
execute if score @s lwt.type matches 1 if score @s lwt.lvl matches 1 run return run function lwtower:fire/ballista_1
execute if score @s lwt.type matches 1 if score @s lwt.lvl matches 2 run return run function lwtower:fire/ballista_2
execute if score @s lwt.type matches 1 if score @s lwt.lvl matches 3 run return run function lwtower:fire/ballista_3
execute if score @s lwt.type matches 2 if score @s lwt.lvl matches 1 run return run function lwtower:fire/repeater_1
execute if score @s lwt.type matches 2 if score @s lwt.lvl matches 2 run return run function lwtower:fire/repeater_2
execute if score @s lwt.type matches 2 if score @s lwt.lvl matches 3 run return run function lwtower:fire/repeater_3
execute if score @s lwt.type matches 3 if score @s lwt.lvl matches 1 run return run function lwtower:fire/obelisk_1
execute if score @s lwt.type matches 3 if score @s lwt.lvl matches 2 run return run function lwtower:fire/obelisk_2
execute if score @s lwt.type matches 3 if score @s lwt.lvl matches 3 run return run function lwtower:fire/obelisk_3
execute if score @s lwt.type matches 4 if score @s lwt.lvl matches 1 run return run function lwtower:fire/flak_1
execute if score @s lwt.type matches 4 if score @s lwt.lvl matches 2 run return run function lwtower:fire/flak_2
execute if score @s lwt.type matches 4 if score @s lwt.lvl matches 3 run return run function lwtower:fire/flak_3
execute if score @s lwt.type matches 5 if score @s lwt.lvl matches 1 run return run function lwtower:fire/pylon_1
execute if score @s lwt.type matches 5 if score @s lwt.lvl matches 2 run return run function lwtower:fire/pylon_2
execute if score @s lwt.type matches 5 if score @s lwt.lvl matches 3 run return run function lwtower:fire/pylon_3
execute if score @s lwt.type matches 6 if score @s lwt.lvl matches 1 run return run function lwtower:fire/watchtower_1
execute if score @s lwt.type matches 6 if score @s lwt.lvl matches 2 run return run function lwtower:fire/watchtower_2
execute if score @s lwt.type matches 6 if score @s lwt.lvl matches 3 run return run function lwtower:fire/watchtower_3
execute if score @s lwt.type matches 7 if score @s lwt.lvl matches 1 run return run function lwtower:fire/cannon_1
execute if score @s lwt.type matches 7 if score @s lwt.lvl matches 2 run return run function lwtower:fire/cannon_2
execute if score @s lwt.type matches 7 if score @s lwt.lvl matches 3 run return run function lwtower:fire/cannon_3
