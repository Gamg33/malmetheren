# Idempotent: callers check lwd.q2; re-check here so a reward can never be paid twice.
execute if score @s lwd.q2 matches 1 run return 0
scoreboard players set @s lwd.q2 1
scoreboard players add @s lwd.marks 5
advancement grant @s only lwdemo:q2
playsound minecraft:entity.player.levelup player @s ~ ~ ~ 1 1
tellraw @s ["",{"text":"[Hall] ","color":"gold"},{"text":"Quest complete: ","color":"green"},{"text":"Arm Yourself","bold":true},{"text":" (+5 Marks)","color":"gold"}]
function lwdemo:quest/next_hint
