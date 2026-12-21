# Idempotent: callers check lwd.q7; re-check here so a reward can never be paid twice.
execute if score @s lwd.q7 matches 1 run return 0
scoreboard players set @s lwd.q7 1
scoreboard players add @s lwd.marks 50
advancement grant @s only lwdemo:q7
playsound minecraft:entity.player.levelup player @s ~ ~ ~ 1 1
tellraw @s ["",{"text":"[Hall] ","color":"gold"},{"text":"Quest complete: ","color":"green"},{"text":"Hold the Line","bold":true},{"text":" (+50 Marks)","color":"gold"}]
function lwdemo:quest/next_hint
