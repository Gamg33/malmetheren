# Idempotent: callers check lwd.q5; re-check here so a reward can never be paid twice.
execute if score @s lwd.q5 matches 1 run return 0
scoreboard players set @s lwd.q5 1
scoreboard players add @s lwd.marks 15
advancement grant @s only lwdemo:q5
playsound minecraft:entity.player.levelup player @s ~ ~ ~ 1 1
tellraw @s ["",{"text":"[Hall] ","color":"gold"},{"text":"Quest complete: ","color":"green"},{"text":"Prove Yourself","bold":true},{"text":" (+15 Marks)","color":"gold"}]
function lwdemo:quest/next_hint
