function lwtower:admin/remove_all
kill @e[tag=lwt.rdeco]
kill @e[tag=lwt.rpad]
kill @e[tag=lwt.trap]
kill @e[tag=lwt.trapfx]
function lwtower:range/clear
bossbar remove lwtower:range
scoreboard objectives remove lwt.data
scoreboard objectives remove lwt.tmp
scoreboard objectives remove lwt.type
scoreboard objectives remove lwt.lvl
scoreboard objectives remove lwt.cd
scoreboard objectives remove lwt.hp
scoreboard objectives remove lwt.maxhp
scoreboard objectives remove lwt.id
scoreboard objectives remove lwt.owner
scoreboard objectives remove lwt.spent
scoreboard objectives remove lwt.pid
scoreboard objectives remove lwt.near
scoreboard objectives remove lwt.trapcd
scoreboard objectives remove lwt.repcd
scoreboard objectives remove lwt.life
scoreboard objectives remove lwt.build
scoreboard objectives remove lwt.act
say [lwtower] uninstalled; now run /datapack disable "file/livingworld_towers"
