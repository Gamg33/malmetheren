# Foes that reach the Range Keeper count as leaked and vanish; strays are removed.
execute as @e[tag=lwt.foe] at @s if entity @e[tag=lwt.rkeeper,distance=..2.5] run function lwtower:range/leak
execute as @e[tag=lwt.foe] unless entity @s[x=266,y=45,z=-68,dx=68,dy=80,dz=132] run kill @s
tag @a remove lwt.inrange
tag @a[x=276,y=55,z=-58,dx=48,dy=60,dz=112] add lwt.inrange
execute store result score #rfoes lwt.data if entity @e[tag=lwt.foe]
bossbar set lwtower:range players @a[tag=lwt.inrange]
bossbar set lwtower:range name [{"text":"Tower Range  ","color":"aqua"},{"text":"foes ","color":"gray"},{"score":{"name":"#rfoes","objective":"lwt.data"}},{"text":"   leaked ","color":"gray"},{"score":{"name":"#rleak","objective":"lwt.data"},"color":"red"},{"text":"   towers ","color":"gray"},{"score":{"name":"#towers","objective":"lwt.data"}}]
execute if entity @a[tag=lwt.inrange] run bossbar set lwtower:range visible true
execute unless entity @a[tag=lwt.inrange] run bossbar set lwtower:range visible false
