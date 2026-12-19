function lwdemo:trial/end_common
tellraw @a ["",{"text":"[Hall] ","color":"gold"},{"text":"The Ward shattered and the Trial is lost. ","color":"red"},"Nothing is taken from you; regroup, re-arm and try again from the altar."]
tag @a remove lwd.trial_p
