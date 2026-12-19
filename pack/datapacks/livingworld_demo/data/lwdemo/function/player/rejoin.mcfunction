scoreboard players set @s lwd.leave 0
tellraw @s ["",{"text":"[Hall] ","color":"gold"},"Welcome back. Your class, Marks and quests are kept. ",{"text":"[Journal]","color":"green","clickEvent":{"action":"run_command","value":"/trigger lwd.menu set 2"}}]
