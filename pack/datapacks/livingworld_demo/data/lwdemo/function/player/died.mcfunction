scoreboard players set @s lwd.deaths 0
tag @s add lwd.dead
# keepInventory may be on: the banner still falls where its bearer fell.
execute if items entity @s container.* *[minecraft:custom_data={lwd_flag:1b}] run function lwdemo:flag/drop_from_dead
execute if items entity @s armor.head *[minecraft:custom_data={lwd_flag:1b}] run function lwdemo:flag/drop_from_dead
execute if items entity @s weapon.offhand *[minecraft:custom_data={lwd_flag:1b}] run function lwdemo:flag/drop_from_dead
