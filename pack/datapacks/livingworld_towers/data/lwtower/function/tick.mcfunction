scoreboard players add #t lwt.data 1
scoreboard players enable @a lwt.build
scoreboard players enable @a lwt.act
execute as @a unless score @s lwt.pid matches 1.. run function lwtower:player/assign
execute as @a[scores={lwt.build=1..}] at @s run function lwtower:act/build
execute as @a[scores={lwt.act=1..}] at @s run function lwtower:act/dispatch
scoreboard players remove @a[scores={lwt.trapcd=1..}] lwt.trapcd 1
scoreboard players remove @a[scores={lwt.repcd=1..}] lwt.repcd 1
scoreboard players operation #m lwt.tmp = #t lwt.data
scoreboard players operation #m lwt.tmp %= #2 lwt.data
execute if score #m lwt.tmp matches 0 run function lwtower:towers/tick_all
scoreboard players operation #m lwt.tmp = #t lwt.data
scoreboard players operation #m lwt.tmp %= #10 lwt.data
execute if score #m lwt.tmp matches 0 run function lwtower:tick10
scoreboard players operation #m lwt.tmp = #t lwt.data
scoreboard players operation #m lwt.tmp %= #20 lwt.data
execute if score #m lwt.tmp matches 0 run function lwtower:tick20
scoreboard players operation #m lwt.tmp = #t lwt.data
scoreboard players operation #m lwt.tmp %= #100 lwt.data
execute if score #m lwt.tmp matches 0 run function lwtower:pads/refresh
