# Runs on every /reload and server start. Idempotent.
scoreboard objectives add lwt.data dummy
scoreboard objectives add lwt.tmp dummy
scoreboard objectives add lwt.type dummy
scoreboard objectives add lwt.lvl dummy
scoreboard objectives add lwt.cd dummy
scoreboard objectives add lwt.hp dummy
scoreboard objectives add lwt.maxhp dummy
scoreboard objectives add lwt.id dummy
scoreboard objectives add lwt.owner dummy
scoreboard objectives add lwt.spent dummy
scoreboard objectives add lwt.pid dummy
scoreboard objectives add lwt.near dummy
scoreboard objectives add lwt.trapcd dummy
scoreboard objectives add lwt.repcd dummy
scoreboard objectives add lwt.life dummy
scoreboard objectives add lwt.build trigger
scoreboard objectives add lwt.act trigger
# Shared with the demo pack (no-ops when it already created them).
scoreboard objectives add lwd.data dummy
scoreboard objectives add lwd.marks dummy {"text":"Marks","color":"gold"}
execute unless score #version lwt.data matches 1.. run function lwtower:migrate/fresh
execute if score #version lwt.data matches 2.. run tellraw @a ["",{"text":"[Towers] ","color":"aqua"},{"text":"Tower data is newer than this pack. Do not downgrade; restore a backup instead.","color":"red"}]
scoreboard players set #2 lwt.data 2
scoreboard players set #10 lwt.data 10
scoreboard players set #20 lwt.data 20
scoreboard players set #100 lwt.data 100
scoreboard players set #cap lwt.data 16
bossbar add lwtower:range {"text":"Tower Range","color":"aqua"}
bossbar set lwtower:range color blue
function lwtower:pads/refresh
tellraw @a[tag=lwt.admin] ["",{"text":"[Towers] ","color":"aqua"},"Siege towers pack loaded."]
