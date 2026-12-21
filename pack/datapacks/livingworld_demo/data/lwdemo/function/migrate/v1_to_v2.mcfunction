# v2 adds the trial build phase (#phase: 0 idle, 1 build, 2 wave). A trial running during the upgrade is ended safely.
scoreboard players set #phase lwd.data 0
execute if score #trial lwd.data matches 1 run function lwdemo:trial/end_common
scoreboard players set #version lwd.data 2
tellraw @a[tag=lwd.admin] {"text":"[Hall] Demo data migrated v1 -> v2","color":"gold"}
