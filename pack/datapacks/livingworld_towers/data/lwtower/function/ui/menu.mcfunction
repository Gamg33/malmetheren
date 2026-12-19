execute if entity @e[type=minecraft:marker,tag=lwt.tower,distance=..3] run return run function lwtower:ui/menu_tower
execute if entity @e[type=minecraft:marker,tag=lwt.padlike,tag=!lwt.occupied,distance=..2.2] run return run function lwtower:ui/menu_build
function lwtower:ui/help
