# Foes that reach the Range Keeper's courtyard count as leaked and vanish; strays are removed.
execute as @e[tag=lwt.foe,x=296,y=63,z=31,dx=8,dy=8,dz=10] at @s run function lwtower:range/leak
# Foes that dawdle at the lane start for 15 s are nudged 10 blocks down the lane (vanilla pathing to a far
# target sometimes gives up); the lane is walled, so this never puts them anywhere unfair.
scoreboard players add @e[tag=lwt.foe,x=298,y=63,z=-47,dx=4,dy=6,dz=12] lwt.life 1
execute as @e[tag=lwt.foe,scores={lwt.life=15..}] at @s run tp @s ~ ~ ~10
scoreboard players set @e[tag=lwt.foe,scores={lwt.life=15..}] lwt.life 0
execute as @e[tag=lwt.foe] unless entity @s[x=266,y=45,z=-68,dx=68,dy=80,dz=132] run kill @s
tag @a remove lwt.inrange
tag @a[x=276,y=55,z=-58,dx=48,dy=60,dz=112] add lwt.inrange
execute store result score #rfoes lwt.data if entity @e[tag=lwt.foe]
bossbar set lwtower:range players @a[tag=lwt.inrange]
bossbar set lwtower:range name [{"text":"Tower Range  ","color":"aqua"},{"text":"foes ","color":"gray"},{"score":{"name":"#rfoes","objective":"lwt.data"}},{"text":"   leaked ","color":"gray"},{"score":{"name":"#rleak","objective":"lwt.data"},"color":"red"},{"text":"   towers ","color":"gray"},{"score":{"name":"#towers","objective":"lwt.data"}}]
execute if entity @a[tag=lwt.inrange] run bossbar set lwtower:range visible true
execute unless entity @a[tag=lwt.inrange] run bossbar set lwtower:range visible false
