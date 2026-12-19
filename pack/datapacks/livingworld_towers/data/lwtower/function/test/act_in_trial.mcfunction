# Runs an action as if a demo trial were in the given phase, then restores idle, all in one tick so the
# demo pack's own trial logic never sees the fake state.
scoreboard players set #trial lwd.data 1
$scoreboard players set #phase lwd.data $(phase)
$scoreboard players set @e[tag=lwt.buyer] lwt.act $(act)
execute as @e[tag=lwt.buyer] at @s run function lwtower:act/dispatch
scoreboard players set #trial lwd.data 0
scoreboard players set #phase lwd.data 0
