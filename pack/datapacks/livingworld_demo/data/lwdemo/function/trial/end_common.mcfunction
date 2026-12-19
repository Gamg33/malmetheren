scoreboard players set #trial lwd.data 0
scoreboard players set #wave lwd.data 0
execute as @e[tag=lwd.siege] at @s run tp @s ~ -200 ~
kill @e[tag=lwd.siege]
kill @e[tag=lwd.keeper]
bossbar set lwdemo:ward visible false
