# Runs on every /reload and server start. Idempotent.
scoreboard objectives add lwd.data dummy
scoreboard objectives add lwd.marks dummy {"text":"Marks","color":"gold"}
scoreboard objectives add lwd.class dummy
scoreboard objectives add lwd.respecs dummy
scoreboard objectives add lwd.cd dummy
scoreboard objectives add lwd.tmp dummy
scoreboard objectives add lwd.kills dummy
scoreboard objectives add lwd.crate_ok dummy
scoreboard objectives add lwd.trials dummy
scoreboard objectives add lwd.used minecraft.used:minecraft.carrot_on_a_stick
scoreboard objectives add lwd.deaths deathCount
scoreboard objectives add lwd.alive minecraft.custom:minecraft.time_since_death
scoreboard objectives add lwd.dead dummy
scoreboard objectives add lwd.leave minecraft.custom:minecraft.leave_game
scoreboard objectives add lwd.menu trigger
scoreboard objectives add lwd.buy trigger
scoreboard objectives add lwd.sell trigger
scoreboard objectives add lwd.pick trigger
scoreboard objectives add lwd.flag trigger
scoreboard objectives add lwd.trial trigger
scoreboard objectives add lwd.crate trigger
scoreboard objectives add lwd.q1 dummy
scoreboard objectives add lwd.q2 dummy
scoreboard objectives add lwd.q3 dummy
scoreboard objectives add lwd.q4 dummy
scoreboard objectives add lwd.q5 dummy
scoreboard objectives add lwd.q6 dummy
scoreboard objectives add lwd.q7 dummy
scoreboard objectives add lwd.k_zombie minecraft.killed:minecraft.zombie
scoreboard objectives add lwd.k_husk minecraft.killed:minecraft.husk
scoreboard objectives add lwd.k_drowned minecraft.killed:minecraft.drowned
scoreboard objectives add lwd.k_skeleton minecraft.killed:minecraft.skeleton
scoreboard objectives add lwd.k_stray minecraft.killed:minecraft.stray
scoreboard objectives add lwd.k_spider minecraft.killed:minecraft.spider
scoreboard objectives add lwd.k_creeper minecraft.killed:minecraft.creeper
scoreboard objectives add lwd.k_vindicator minecraft.killed:minecraft.vindicator
scoreboard objectives add lwd.k_pillager minecraft.killed:minecraft.pillager
scoreboard objectives add lwd.k_witch minecraft.killed:minecraft.witch
scoreboard objectives setdisplay sidebar lwd.marks
execute unless score #version lwd.data matches 1.. run function lwdemo:migrate/fresh
function lwdemo:migrate/run
bossbar add lwdemo:ward {"text":"Banner Ward","color":"gold"}
bossbar set lwdemo:ward max 20
bossbar set lwdemo:ward color yellow
tellraw @a[tag=lwd.admin] [{"text":"[Hall] ","color":"gold"},"Living World demo pack loaded (data v",{"score":{"name":"#version","objective":"lwd.data"}},")."]
