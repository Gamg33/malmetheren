# Lost (destroyed, placed, stored): it returns to its pedestal. Never silently disappears.
clear @a *[minecraft:custom_data={lwd_flag:1b}]
kill @e[type=minecraft:item,tag=lwd.flag_item]
setblock 0 -59 0 minecraft:white_banner[rotation=0]{patterns:[{pattern:"minecraft:cross",color:"red"},{pattern:"minecraft:border",color:"yellow"}],CustomName:'{"text":"Banner of Beginnings"}'}
scoreboard players set #flag lwd.data 0
tellraw @a ["",{"text":"[Hall] ","color":"gold"},{"text":"The Banner was lost and has returned to the pedestal in the Hall.","color":"yellow"}]
