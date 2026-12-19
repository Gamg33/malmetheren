tag @s add lwd.joined
scoreboard players set @s lwd.marks 100
scoreboard players set @s lwd.class 0
scoreboard players set @s lwd.respecs 0
scoreboard players set @s lwd.cd 0
scoreboard players set @s lwd.q1 0
scoreboard players set @s lwd.q2 0
scoreboard players set @s lwd.q3 0
scoreboard players set @s lwd.q4 0
scoreboard players set @s lwd.q5 0
scoreboard players set @s lwd.q6 0
scoreboard players set @s lwd.q7 0
scoreboard players set @s lwd.kills 0
scoreboard players set @s lwd.crate_ok 0
execute if score #built lwd.data matches 1 run tp @s 0 -60 26 facing 0 -60 0
advancement grant @s only lwdemo:root
title @s times 10 60 20
title @s subtitle {"text":"Choose a calling. Arm yourself. Raise the banner.","color":"gray"}
title @s title {"text":"Hall of Beginnings","color":"gold","bold":true}
function lwdemo:menu/help
