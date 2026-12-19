# Restores the Banner Ward (demo trial) when the Keeper is within range.
execute if score #trial lwd.data matches 1 if score #ward lwd.data matches ..19 if entity @e[tag=lwd.keeper,distance=..10] run function lwtower:fx/ward_mend
effect give @a[distance=..10,gamemode=!spectator] minecraft:resistance 8 0 true
effect give @e[tag=lwt.target,distance=..10] minecraft:weakness 8 0 true
particle minecraft:end_rod ~ ~4 ~ 3.3 0.5 3.3 0.02 40 force
playsound minecraft:block.beacon.ambient block @a[distance=..24] ~ ~ ~ 1.0 1.4
scoreboard players set @s lwt.cd 200
