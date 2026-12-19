clear @a *[minecraft:custom_data={lwd_flag:1b}]
kill @e[type=minecraft:item,tag=lwd.flag_item]
setblock 0 -59 0 minecraft:white_banner[rotation=0]{patterns:[{pattern:"minecraft:cross",color:"red"},{pattern:"minecraft:border",color:"yellow"}],CustomName:'{"text":"Banner of Beginnings"}'}
setblock 0 -59 -110 minecraft:air
scoreboard players set #flag lwd.data 0
scoreboard players set #ambush lwd.data 0
execute if score #trial lwd.data matches 1 run function lwdemo:trial/end_common
