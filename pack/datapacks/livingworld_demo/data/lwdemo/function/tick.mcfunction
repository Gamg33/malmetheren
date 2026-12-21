scoreboard players add #t lwd.data 1
execute as @a[tag=!lwd.joined] run function lwdemo:player/first_join
execute as @a[scores={lwd.leave=1..}] run function lwdemo:player/rejoin
scoreboard players enable @a lwd.menu
scoreboard players enable @a lwd.buy
scoreboard players enable @a lwd.sell
scoreboard players enable @a lwd.pick
scoreboard players enable @a lwd.flag
scoreboard players enable @a lwd.trial
scoreboard players enable @a lwd.crate
execute as @a[scores={lwd.menu=1..}] at @s run function lwdemo:menu/dispatch
execute as @a[scores={lwd.buy=1..}] at @s run function lwdemo:shop/buy_dispatch
execute as @a[scores={lwd.sell=1..}] at @s run function lwdemo:shop/sell_dispatch
execute as @a[scores={lwd.pick=1..}] at @s run function lwdemo:class/pick_dispatch
execute as @a[scores={lwd.flag=1..}] at @s run function lwdemo:flag/request
execute as @a[scores={lwd.trial=1..}] at @s run function lwdemo:trial/request
execute as @a[scores={lwd.crate=1..}] run function lwdemo:trial/crate_dispatch
scoreboard players remove @a[scores={lwd.cd=1..}] lwd.cd 1
execute as @a[scores={lwd.used=1..}] at @s run function lwdemo:class/use_sigil
execute as @a[scores={lwd.deaths=1..}] at @s run function lwdemo:player/died
# time_since_death only counts while alive, so this fires after the respawn, not on the corpse.
execute as @a[scores={lwd.dead=1,lwd.alive=1..}] run function lwdemo:player/respawned
function lwdemo:flag/tick
execute if score #trial lwd.data matches 1 run function lwdemo:trial/tick
function lwdemo:quest/kills
execute if score #built lwd.data matches 1 run function lwdemo:player/zones
scoreboard players operation #m20 lwd.tmp = #t lwd.data
scoreboard players set #20 lwd.data 20
scoreboard players operation #m20 lwd.tmp %= #20 lwd.data
execute if score #m20 lwd.tmp matches 0 if score #built lwd.data matches 1 run function lwdemo:map/sweep
