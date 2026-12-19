execute unless score #rbuilt lwt.data matches 1 run return run tellraw @s ["",{"text":"[Towers] ","color":"aqua"},{"text":"The range is not built yet. An operator runs /function lwtower:setup","color":"red"}]
tp @s 289.5 65 0.5 facing 300 65 0
tellraw @s ["",{"text":"[Towers] ","color":"aqua"},"Welcome to the tower test range. Building is free here. ",{"text":"[Help]","color":"aqua","clickEvent":{"action":"run_command","value":"/trigger lwt.act set 6"}}]
