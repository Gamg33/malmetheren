# Build phase (Dungeon Defenders style): towers may be built on the lwd.pad pads now (see the towers pack).
scoreboard players set #phase lwd.data 1
scoreboard players set #cool lwd.data 600
tag @a remove lwd.ready
tellraw @a[tag=lwd.trial_p] ["",{"text":"[Hall] ","color":"gold"},{"text":"Build phase: 30 s. ","color":"aqua","bold":true},"Build and upgrade towers on the pads, re-arm and position. ",{"text":"[Ready]","color":"green","clickEvent":{"action":"run_command","value":"/trigger lwd.trial set 2"},"hoverEvent":{"action":"show_text","contents":"Everyone ready skips the rest of the build phase"}}]
