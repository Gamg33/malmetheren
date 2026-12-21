function lwdemo:trial/end_common
tellraw @a ["",{"text":"[Hall] ","color":"gold"},{"text":"Nobody stood at the Threshold, so the Trial was called off. ","color":"yellow"},"No penalty."]
tag @a remove lwd.trial_p
