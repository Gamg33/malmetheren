execute if score @s lwd.menu matches 1 run function lwdemo:menu/help
execute if score @s lwd.menu matches 2 run function lwdemo:menu/journal
execute if score @s lwd.menu matches 3 run function lwdemo:menu/balance
execute if score @s lwd.menu matches 4 run function lwdemo:class/respec
execute if score @s lwd.menu matches 5 run function lwdemo:menu/classes
execute if score @s lwd.menu matches 10 run function lwdemo:shop/menu_weapons
execute if score @s lwd.menu matches 11 run function lwdemo:shop/menu_gear
execute if score @s lwd.menu matches 20 run function lwdemo:shop/menu_buy
execute if score @s lwd.menu matches 21 run function lwdemo:shop/menu_sell
scoreboard players set @s lwd.menu 0
