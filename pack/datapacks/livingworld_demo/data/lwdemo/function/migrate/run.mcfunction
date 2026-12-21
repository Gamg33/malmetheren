# Explicit, ordered migrations. Each step upgrades #version by exactly one.
# Current data version: 2. Add 'execute if score #version lwd.data matches N run function lwdemo:migrate/vN_to_vN+1' here.
execute if score #version lwd.data matches 1 run function lwdemo:migrate/v1_to_v2
execute if score #version lwd.data matches 3.. run tellraw @a [{"text":"[Hall] ","color":"gold"},{"text":"Demo data is newer than this pack. Do not downgrade; restore a backup instead.","color":"red"}]
