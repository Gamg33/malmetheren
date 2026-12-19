execute as @e[type=minecraft:item_display,tag=lwt.head,distance=..8] if score @s lwt.id = #id lwt.tmp at @s run tp @s ~ ~ ~ facing entity @e[tag=lwt.aim,limit=1] eyes
