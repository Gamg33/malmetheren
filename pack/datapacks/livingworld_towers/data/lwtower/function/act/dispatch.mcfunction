execute if score @s lwt.act matches 1 run function lwtower:ui/menu
execute if score @s lwt.act matches 2 run function lwtower:act/upgrade
execute if score @s lwt.act matches 3 run function lwtower:act/sell
execute if score @s lwt.act matches 4 run function lwtower:act/repair
execute if score @s lwt.act matches 5 run function lwtower:act/trap
execute if score @s lwt.act matches 6 run function lwtower:ui/help
execute if score @s lwt.act matches 10 run function lwtower:range/wave_request
execute if score @s lwt.act matches 11 run function lwtower:range/clear_request
execute if score @s lwt.act matches 12 run function lwtower:range/reset_request
execute if score @s lwt.act matches 20 run function lwtower:range/goto
execute if score @s lwt.act matches 21 run function lwtower:range/back
scoreboard players set @s lwt.act 0
