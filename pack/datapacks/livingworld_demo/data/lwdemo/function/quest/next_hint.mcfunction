# Shows the first unfinished quest in order (quests can be done in any order).
execute unless score @s lwd.q1 matches 1 run tellraw @s ["",{"text":"Next: ","color":"yellow"},{"text":"A Calling","bold":true},{"text":" - Choose your class at one of the twelve shrines.","color":"gray"}]
execute unless score @s lwd.q1 matches 1 run return 0
execute unless score @s lwd.q2 matches 1 run tellraw @s ["",{"text":"Next: ","color":"yellow"},{"text":"Arm Yourself","bold":true},{"text":" - Buy something at the Armory.","color":"gray"}]
execute unless score @s lwd.q2 matches 1 run return 0
execute unless score @s lwd.q3 matches 1 run tellraw @s ["",{"text":"Next: ","color":"yellow"},{"text":"Honest Work","bold":true},{"text":" - Sell goods at the Exchange (wheat from the Common Field works).","color":"gray"}]
execute unless score @s lwd.q3 matches 1 run return 0
execute unless score @s lwd.q4 matches 1 run tellraw @s ["",{"text":"Next: ","color":"yellow"},{"text":"Fair Trade","bold":true},{"text":" - Buy a resource at the Exchange instead of mining it.","color":"gray"}]
execute unless score @s lwd.q4 matches 1 run return 0
execute unless score @s lwd.q5 matches 1 run tellraw @s ["",{"text":"Next: ","color":"yellow"},{"text":"Prove Yourself","bold":true},{"text":" - Slay 5 hostile creatures.","color":"gray"}]
execute unless score @s lwd.q5 matches 1 run return 0
execute unless score @s lwd.q6 matches 1 run tellraw @s ["",{"text":"Next: ","color":"yellow"},{"text":"The Banner Bearer","bold":true},{"text":" - Carry the Banner of Beginnings to the Threshold altar, north up the road.","color":"gray"}]
execute unless score @s lwd.q6 matches 1 run return 0
execute unless score @s lwd.q7 matches 1 run tellraw @s ["",{"text":"Next: ","color":"yellow"},{"text":"Hold the Line","bold":true},{"text":" - Win the Trial of the Banner at the Threshold.","color":"gray"}]
execute unless score @s lwd.q7 matches 1 run return 0
