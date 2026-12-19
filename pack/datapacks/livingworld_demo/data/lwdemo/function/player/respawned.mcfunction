# The vanilla respawn search puts players on the hall roof (top block at spawn). Bring them inside,
# unless they set their own bed or anchor spawn.
scoreboard players set @s lwd.dead 0
execute unless data entity @s SpawnX if score #built lwd.data matches 1 run tp @s 0 65 26 facing 0 65 0
