scoreboard players add #ward lwd.data 1
execute at @e[tag=lwd.keeper,limit=1] run particle minecraft:heart ~ ~2.3 ~ 0.3 0.2 0.3 0 3
execute at @e[tag=lwd.keeper,limit=1] run playsound minecraft:block.beacon.power_select block @a[distance=..24] ~ ~ ~ 0.6 1.6
