scoreboard players remove #ward lwd.data 2
execute if entity @s[type=minecraft:vindicator] run scoreboard players remove #ward lwd.data 2
particle minecraft:explosion ~ ~1 ~ 0 0 0 0 1
playsound minecraft:block.anvil.land hostile @a ~ ~ ~ 0.6 1.4
tp @s ~ -200 ~
kill @s
