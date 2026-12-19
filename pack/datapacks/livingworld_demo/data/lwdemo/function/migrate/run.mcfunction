# Explicit, ordered migrations. Each step upgrades #version by exactly one.
# Current data version: 1. Add 'execute if score #version lwd.data matches N run function lwdemo:migrate/vN_to_vN+1' here.
execute if score #version lwd.data matches 2.. run tellraw @a [{"text":"[Hall] ","color":"gold"},{"text":"Demo data is newer than this pack. Do not downgrade; restore a backup instead.","color":"red"}]
