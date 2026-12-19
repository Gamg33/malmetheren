# Idempotent: callers check lwd.q6; re-check here so a reward can never be paid twice.
execute if score @s lwd.q6 matches 1 run return 0
scoreboard players set @s lwd.q6 1
scoreboard players add @s lwd.marks 20
advancement grant @s only lwdemo:q6
playsound minecraft:entity.player.levelup player @s ~ ~ ~ 1 1
tellraw @s ["",{"text":"[Hall] ","color":"gold"},{"text":"Quest complete: ","color":"green"},{"text":"The Banner Bearer","bold":true},{"text":" (+20 Marks)","color":"gold"}]
function lwdemo:quest/next_hint
