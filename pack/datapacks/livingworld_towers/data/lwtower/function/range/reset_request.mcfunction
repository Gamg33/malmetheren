execute as @e[type=minecraft:marker,tag=lwt.tower,x=286,y=60,z=-48,dx=28,dy=20,dz=92] at @s run function lwtower:tower/remove
tellraw @s ["",{"text":"[Towers] ","color":"aqua"},"Range towers removed."]
