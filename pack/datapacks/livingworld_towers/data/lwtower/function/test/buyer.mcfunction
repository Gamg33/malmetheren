kill @e[tag=lwt.buyer]
$summon minecraft:armor_stand $(x) $(y) $(z) {Tags:["lwt.buyer"],Invisible:1b,NoGravity:1b,Invulnerable:1b}
$scoreboard players set @e[tag=lwt.buyer] lwd.marks $(marks)
execute as @e[tag=lwt.buyer] run function lwtower:player/assign
