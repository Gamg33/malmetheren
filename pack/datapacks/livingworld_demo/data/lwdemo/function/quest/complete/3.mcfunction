# Idempotent: callers check lwd.q3; re-check here so a reward can never be paid twice.
execute if score @s lwd.q3 matches 1 run return 0
scoreboard players set @s lwd.q3 1
scoreboard players add @s lwd.marks 10
advancement grant @s only lwdemo:q3
playsound minecraft:entity.player.levelup player @s ~ ~ ~ 1 1
tellraw @s ["",{"text":"[Hall] ","color":"gold"},{"text":"Quest complete: ","color":"green"},{"text":"Honest Work","bold":true},{"text":" (+10 Marks)","color":"gold"}]
function lwdemo:quest/next_hint
