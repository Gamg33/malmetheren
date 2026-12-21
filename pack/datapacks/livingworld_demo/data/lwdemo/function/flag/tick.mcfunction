tag @a remove lwd.carrier
execute as @a if items entity @s container.* *[minecraft:custom_data={lwd_flag:1b}] run tag @s add lwd.carrier
execute as @a if items entity @s armor.head *[minecraft:custom_data={lwd_flag:1b}] run tag @s add lwd.carrier
execute as @a if items entity @s weapon.offhand *[minecraft:custom_data={lwd_flag:1b}] run tag @s add lwd.carrier
execute as @a if items entity @s player.cursor *[minecraft:custom_data={lwd_flag:1b}] run tag @s add lwd.carrier
execute as @a if items entity @s player.crafting.* *[minecraft:custom_data={lwd_flag:1b}] run tag @s add lwd.carrier
# On the pedestal or planted: any stray copy (chest, crafting grid) is removed; the world block is the truth.
execute if score #flag lwd.data matches 0 run clear @a[tag=lwd.carrier] *[minecraft:custom_data={lwd_flag:1b}]
execute if score #flag lwd.data matches 3 run clear @a[tag=lwd.carrier] *[minecraft:custom_data={lwd_flag:1b}]
execute if score #flag lwd.data matches 0 run return 0
execute if score #flag lwd.data matches 3 run return 0
# In play (1 carried, 2 dropped):
execute if entity @a[tag=lwd.carrier] run function lwdemo:flag/carried
execute unless entity @a[tag=lwd.carrier] if entity @e[type=minecraft:item,tag=lwd.flag_item] run scoreboard players set #flag lwd.data 2
execute unless entity @a[tag=lwd.carrier] unless entity @e[type=minecraft:item,tag=lwd.flag_item] as @e[type=minecraft:item] if items entity @s contents *[minecraft:custom_data={lwd_flag:1b}] run function lwdemo:flag/mark_dropped
execute unless entity @a[tag=lwd.carrier] unless entity @e[type=minecraft:item,tag=lwd.flag_item] run function lwdemo:flag/return
