scoreboard players set @s lwd.used 0
execute unless items entity @s weapon.mainhand minecraft:carrot_on_a_stick[minecraft:custom_data={lwd_sigil:1b}] unless items entity @s weapon.offhand minecraft:carrot_on_a_stick[minecraft:custom_data={lwd_sigil:1b}] run return 0
execute if score @s lwd.class matches 0 run return 0
execute if score @s lwd.cd matches 1.. run function lwdemo:class/on_cooldown
execute if score @s lwd.cd matches 1.. run return 0
function lwdemo:class/cast
