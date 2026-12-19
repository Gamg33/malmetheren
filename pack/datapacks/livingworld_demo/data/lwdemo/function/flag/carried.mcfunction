scoreboard players set #flag lwd.data 1
kill @e[type=minecraft:item,tag=lwd.flag_item]
scoreboard players operation #m lwd.tmp = #t lwd.data
scoreboard players set #20 lwd.data 20
scoreboard players operation #m lwd.tmp %= #20 lwd.data
execute if score #m lwd.tmp matches 0 run effect give @a[tag=lwd.carrier] minecraft:glowing 2 0 true
execute if score #m lwd.tmp matches 0 run effect give @a[tag=lwd.carrier] minecraft:slowness 2 0 true
execute if score #ambush lwd.data matches 0 if entity @a[tag=lwd.carrier,x=-12,y=-64,z=-72,dx=24,dy=20,dz=8] run function lwdemo:flag/ambush
execute positioned 0.5 -60 -110.5 if entity @a[tag=lwd.carrier,distance=..4] run function lwdemo:campaign/start
