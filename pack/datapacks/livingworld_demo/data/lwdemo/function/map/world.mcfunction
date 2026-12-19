# Builds the Hall of Beginnings, the road, fields and the Threshold. Idempotent; called by lwdemo:setup.
kill @e[tag=lwd.deco]
fill -17 65 -31 17 80 31 minecraft:air
fill -16 64 -30 16 77 30 minecraft:stone_bricks hollow
fill -17 64 -31 17 64 31 minecraft:stone_bricks
fill -16 64 -30 -16 77 -30 minecraft:deepslate_bricks
fill 16 64 -30 16 77 -30 minecraft:deepslate_bricks
fill -16 64 -25 -16 77 -25 minecraft:deepslate_bricks
fill 16 64 -25 16 77 -25 minecraft:deepslate_bricks
fill -16 64 -20 -16 77 -20 minecraft:deepslate_bricks
fill 16 64 -20 16 77 -20 minecraft:deepslate_bricks
fill -16 64 -15 -16 77 -15 minecraft:deepslate_bricks
fill 16 64 -15 16 77 -15 minecraft:deepslate_bricks
fill -16 64 -10 -16 77 -10 minecraft:deepslate_bricks
fill 16 64 -10 16 77 -10 minecraft:deepslate_bricks
fill -16 64 -5 -16 77 -5 minecraft:deepslate_bricks
fill 16 64 -5 16 77 -5 minecraft:deepslate_bricks
fill -16 64 0 -16 77 0 minecraft:deepslate_bricks
fill 16 64 0 16 77 0 minecraft:deepslate_bricks
fill -16 64 5 -16 77 5 minecraft:deepslate_bricks
fill 16 64 5 16 77 5 minecraft:deepslate_bricks
fill -16 64 10 -16 77 10 minecraft:deepslate_bricks
fill 16 64 10 16 77 10 minecraft:deepslate_bricks
fill -16 64 15 -16 77 15 minecraft:deepslate_bricks
fill 16 64 15 16 77 15 minecraft:deepslate_bricks
fill -16 64 20 -16 77 20 minecraft:deepslate_bricks
fill 16 64 20 16 77 20 minecraft:deepslate_bricks
fill -16 64 25 -16 77 25 minecraft:deepslate_bricks
fill 16 64 25 16 77 25 minecraft:deepslate_bricks
fill -16 64 30 -16 77 30 minecraft:deepslate_bricks
fill 16 64 30 16 77 30 minecraft:deepslate_bricks
fill -16 64 -30 -16 77 -30 minecraft:deepslate_bricks
fill -16 64 30 -16 77 30 minecraft:deepslate_bricks
fill -12 64 -30 -12 77 -30 minecraft:deepslate_bricks
fill -12 64 30 -12 77 30 minecraft:deepslate_bricks
fill -8 64 -30 -8 77 -30 minecraft:deepslate_bricks
fill -8 64 30 -8 77 30 minecraft:deepslate_bricks
fill -4 64 -30 -4 77 -30 minecraft:deepslate_bricks
fill -4 64 30 -4 77 30 minecraft:deepslate_bricks
fill 0 64 -30 0 77 -30 minecraft:deepslate_bricks
fill 0 64 30 0 77 30 minecraft:deepslate_bricks
fill 4 64 -30 4 77 -30 minecraft:deepslate_bricks
fill 4 64 30 4 77 30 minecraft:deepslate_bricks
fill 8 64 -30 8 77 -30 minecraft:deepslate_bricks
fill 8 64 30 8 77 30 minecraft:deepslate_bricks
fill 12 64 -30 12 77 -30 minecraft:deepslate_bricks
fill 12 64 30 12 77 30 minecraft:deepslate_bricks
fill 16 64 -30 16 77 -30 minecraft:deepslate_bricks
fill 16 64 30 16 77 30 minecraft:deepslate_bricks
fill -16 77 -30 16 77 30 minecraft:deepslate_tiles
fill -15 77 -29 15 77 29 minecraft:spruce_planks
fill -2 77 -28 2 77 28 minecraft:glass
fill -16 71 -27 -16 73 -26 minecraft:glass_pane
fill 16 71 -27 16 73 -26 minecraft:glass_pane
fill -16 71 -22 -16 73 -21 minecraft:glass_pane
fill 16 71 -22 16 73 -21 minecraft:glass_pane
fill -16 71 -17 -16 73 -16 minecraft:glass_pane
fill 16 71 -17 16 73 -16 minecraft:glass_pane
fill -16 71 -12 -16 73 -11 minecraft:glass_pane
fill 16 71 -12 16 73 -11 minecraft:glass_pane
fill -16 71 -7 -16 73 -6 minecraft:glass_pane
fill 16 71 -7 16 73 -6 minecraft:glass_pane
fill -16 71 -2 -16 73 -1 minecraft:glass_pane
fill 16 71 -2 16 73 -1 minecraft:glass_pane
fill -16 71 3 -16 73 4 minecraft:glass_pane
fill 16 71 3 16 73 4 minecraft:glass_pane
fill -16 71 8 -16 73 9 minecraft:glass_pane
fill 16 71 8 16 73 9 minecraft:glass_pane
fill -16 71 13 -16 73 14 minecraft:glass_pane
fill 16 71 13 16 73 14 minecraft:glass_pane
fill -16 71 18 -16 73 19 minecraft:glass_pane
fill 16 71 18 16 73 19 minecraft:glass_pane
fill -16 71 23 -16 73 24 minecraft:glass_pane
fill 16 71 23 16 73 24 minecraft:glass_pane
fill -16 71 28 -16 73 29 minecraft:glass_pane
fill 16 71 28 16 73 29 minecraft:glass_pane
fill -15 64 -29 15 64 29 minecraft:spruce_planks
fill -2 64 -29 2 64 29 minecraft:polished_andesite
fill -1 65 -29 1 65 -5 minecraft:red_carpet
fill -1 65 5 1 65 29 minecraft:red_carpet
fill -4 64 -4 4 64 4 minecraft:polished_deepslate
fill -3 64 -3 3 64 3 minecraft:chiseled_stone_bricks
setblock -13 75 -27 minecraft:light[level=15]
setblock -13 75 -21 minecraft:light[level=15]
setblock -13 75 -15 minecraft:light[level=15]
setblock -13 75 -9 minecraft:light[level=15]
setblock -13 75 -3 minecraft:light[level=15]
setblock -13 75 3 minecraft:light[level=15]
setblock -13 75 9 minecraft:light[level=15]
setblock -13 75 15 minecraft:light[level=15]
setblock -13 75 21 minecraft:light[level=15]
setblock -13 75 27 minecraft:light[level=15]
setblock -7 75 -27 minecraft:light[level=15]
setblock -7 75 -21 minecraft:light[level=15]
setblock -7 75 -15 minecraft:light[level=15]
setblock -7 75 -9 minecraft:light[level=15]
setblock -7 75 -3 minecraft:light[level=15]
setblock -7 75 3 minecraft:light[level=15]
setblock -7 75 9 minecraft:light[level=15]
setblock -7 75 15 minecraft:light[level=15]
setblock -7 75 21 minecraft:light[level=15]
setblock -7 75 27 minecraft:light[level=15]
setblock -1 75 -27 minecraft:light[level=15]
setblock -1 75 -21 minecraft:light[level=15]
setblock -1 75 -15 minecraft:light[level=15]
setblock -1 75 -9 minecraft:light[level=15]
setblock -1 75 -3 minecraft:light[level=15]
setblock -1 75 3 minecraft:light[level=15]
setblock -1 75 9 minecraft:light[level=15]
setblock -1 75 15 minecraft:light[level=15]
setblock -1 75 21 minecraft:light[level=15]
setblock -1 75 27 minecraft:light[level=15]
setblock 5 75 -27 minecraft:light[level=15]
setblock 5 75 -21 minecraft:light[level=15]
setblock 5 75 -15 minecraft:light[level=15]
setblock 5 75 -9 minecraft:light[level=15]
setblock 5 75 -3 minecraft:light[level=15]
setblock 5 75 3 minecraft:light[level=15]
setblock 5 75 9 minecraft:light[level=15]
setblock 5 75 15 minecraft:light[level=15]
setblock 5 75 21 minecraft:light[level=15]
setblock 5 75 27 minecraft:light[level=15]
setblock 11 75 -27 minecraft:light[level=15]
setblock 11 75 -21 minecraft:light[level=15]
setblock 11 75 -15 minecraft:light[level=15]
setblock 11 75 -9 minecraft:light[level=15]
setblock 11 75 -3 minecraft:light[level=15]
setblock 11 75 3 minecraft:light[level=15]
setblock 11 75 9 minecraft:light[level=15]
setblock 11 75 15 minecraft:light[level=15]
setblock 11 75 21 minecraft:light[level=15]
setblock 11 75 27 minecraft:light[level=15]
setblock -8 76 -20 minecraft:chain
setblock -8 75 -20 minecraft:lantern[hanging=true]
setblock 8 76 -20 minecraft:chain
setblock 8 75 -20 minecraft:lantern[hanging=true]
setblock -8 76 0 minecraft:chain
setblock -8 75 0 minecraft:lantern[hanging=true]
setblock 8 76 0 minecraft:chain
setblock 8 75 0 minecraft:lantern[hanging=true]
setblock -8 76 20 minecraft:chain
setblock -8 75 20 minecraft:lantern[hanging=true]
setblock 8 76 20 minecraft:chain
setblock 8 75 20 minecraft:lantern[hanging=true]
setblock 0 76 -14 minecraft:chain
setblock 0 75 -14 minecraft:lantern[hanging=true]
setblock 0 76 14 minecraft:chain
setblock 0 75 14 minecraft:lantern[hanging=true]
fill -2 65 -30 2 69 -30 minecraft:air
fill -3 70 -30 3 70 -30 minecraft:chiseled_stone_bricks
setblock 0 65 0 minecraft:gold_block
setblock 0 66 0 minecraft:white_banner[rotation=0]{patterns:[{pattern:"minecraft:cross",color:"red"},{pattern:"minecraft:border",color:"yellow"}],CustomName:'{"text":"Banner of Beginnings"}'}
setblock 0 65 1 minecraft:dark_oak_wall_sign[facing=south]{is_waxed:1b,front_text:{messages:['{"text":"Raise the","color":"dark_red","bold":true,"clickEvent":{"action":"run_command","value":"/trigger lwd.flag set 1"}}','{"text":"Banner","color":"dark_red","bold":true}','{"text":"Carry it north"}','{"text":"to the Threshold"}'],has_glowing_text:1b}} replace
setblock 0 65 -1 minecraft:dark_oak_wall_sign[facing=north]{is_waxed:1b,front_text:{messages:['{"text":"Raise the","color":"dark_red","bold":true,"clickEvent":{"action":"run_command","value":"/trigger lwd.flag set 1"}}','{"text":"Banner","color":"dark_red","bold":true}','{"text":"Carry it north"}','{"text":"to the Threshold"}'],has_glowing_text:1b}} replace
setblock -3 65 -3 minecraft:polished_blackstone_wall
setblock -3 66 -3 minecraft:lantern
setblock 3 65 -3 minecraft:polished_blackstone_wall
setblock 3 66 -3 minecraft:lantern
setblock -3 65 3 minecraft:polished_blackstone_wall
setblock -3 66 3 minecraft:lantern
setblock 3 65 3 minecraft:polished_blackstone_wall
setblock 3 66 3 minecraft:lantern
setblock -14 65 -12 minecraft:chiseled_stone_bricks
setblock -15 68 -12 minecraft:red_wall_banner[facing=east]
setblock -13 65 -12 minecraft:spruce_wall_sign[facing=east]{is_waxed:1b,front_text:{messages:['{"text":"Fighter","color":"black","bold":true,"clickEvent":{"action":"run_command","value":"/trigger lwd.pick set 1"}}','{"text":"Frontline"}','{"text":""}','{"text":"Click to choose","color":"dark_green"}']}} replace
setblock -14 65 -7 minecraft:chiseled_stone_bricks
setblock -15 68 -7 minecraft:blue_wall_banner[facing=east]
setblock -13 65 -7 minecraft:spruce_wall_sign[facing=east]{is_waxed:1b,front_text:{messages:['{"text":"Wizard","color":"black","bold":true,"clickEvent":{"action":"run_command","value":"/trigger lwd.pick set 2"}}','{"text":"Ranged control"}','{"text":""}','{"text":"Click to choose","color":"dark_green"}']}} replace
setblock -14 65 -2 minecraft:chiseled_stone_bricks
setblock -15 68 -2 minecraft:white_wall_banner[facing=east]
setblock -13 65 -2 minecraft:spruce_wall_sign[facing=east]{is_waxed:1b,front_text:{messages:['{"text":"Cleric","color":"black","bold":true,"clickEvent":{"action":"run_command","value":"/trigger lwd.pick set 3"}}','{"text":"Healer"}','{"text":""}','{"text":"Click to choose","color":"dark_green"}']}} replace
setblock -14 65 3 minecraft:chiseled_stone_bricks
setblock -15 68 3 minecraft:gray_wall_banner[facing=east]
setblock -13 65 3 minecraft:spruce_wall_sign[facing=east]{is_waxed:1b,front_text:{messages:['{"text":"Rogue","color":"black","bold":true,"clickEvent":{"action":"run_command","value":"/trigger lwd.pick set 4"}}','{"text":"Scout and burst"}','{"text":""}','{"text":"Click to choose","color":"dark_green"}']}} replace
setblock -14 65 8 minecraft:chiseled_stone_bricks
setblock -15 68 8 minecraft:orange_wall_banner[facing=east]
setblock -13 65 8 minecraft:spruce_wall_sign[facing=east]{is_waxed:1b,front_text:{messages:['{"text":"Barbarian","color":"black","bold":true,"clickEvent":{"action":"run_command","value":"/trigger lwd.pick set 5"}}','{"text":"Bruiser"}','{"text":""}','{"text":"Click to choose","color":"dark_green"}']}} replace
setblock -14 65 13 minecraft:chiseled_stone_bricks
setblock -15 68 13 minecraft:magenta_wall_banner[facing=east]
setblock -13 65 13 minecraft:spruce_wall_sign[facing=east]{is_waxed:1b,front_text:{messages:['{"text":"Bard","color":"black","bold":true,"clickEvent":{"action":"run_command","value":"/trigger lwd.pick set 6"}}','{"text":"Support"}','{"text":""}','{"text":"Click to choose","color":"dark_green"}']}} replace
setblock 14 65 -12 minecraft:chiseled_stone_bricks
setblock 15 68 -12 minecraft:green_wall_banner[facing=west]
setblock 13 65 -12 minecraft:spruce_wall_sign[facing=west]{is_waxed:1b,front_text:{messages:['{"text":"Druid","color":"black","bold":true,"clickEvent":{"action":"run_command","value":"/trigger lwd.pick set 7"}}','{"text":"Nature control"}','{"text":""}','{"text":"Click to choose","color":"dark_green"}']}} replace
setblock 14 65 -7 minecraft:chiseled_stone_bricks
setblock 15 68 -7 minecraft:brown_wall_banner[facing=west]
setblock 13 65 -7 minecraft:spruce_wall_sign[facing=west]{is_waxed:1b,front_text:{messages:['{"text":"Monk","color":"black","bold":true,"clickEvent":{"action":"run_command","value":"/trigger lwd.pick set 8"}}','{"text":"Mobility"}','{"text":""}','{"text":"Click to choose","color":"dark_green"}']}} replace
setblock 14 65 -2 minecraft:chiseled_stone_bricks
setblock 15 68 -2 minecraft:yellow_wall_banner[facing=west]
setblock 13 65 -2 minecraft:spruce_wall_sign[facing=west]{is_waxed:1b,front_text:{messages:['{"text":"Paladin","color":"black","bold":true,"clickEvent":{"action":"run_command","value":"/trigger lwd.pick set 9"}}','{"text":"Tank and support"}','{"text":""}','{"text":"Click to choose","color":"dark_green"}']}} replace
setblock 14 65 3 minecraft:chiseled_stone_bricks
setblock 15 68 3 minecraft:lime_wall_banner[facing=west]
setblock 13 65 3 minecraft:spruce_wall_sign[facing=west]{is_waxed:1b,front_text:{messages:['{"text":"Ranger","color":"black","bold":true,"clickEvent":{"action":"run_command","value":"/trigger lwd.pick set 10"}}','{"text":"Ranged scout"}','{"text":""}','{"text":"Click to choose","color":"dark_green"}']}} replace
setblock 14 65 8 minecraft:chiseled_stone_bricks
setblock 15 68 8 minecraft:purple_wall_banner[facing=west]
setblock 13 65 8 minecraft:spruce_wall_sign[facing=west]{is_waxed:1b,front_text:{messages:['{"text":"Sorcerer","color":"black","bold":true,"clickEvent":{"action":"run_command","value":"/trigger lwd.pick set 11"}}','{"text":"Burst caster"}','{"text":""}','{"text":"Click to choose","color":"dark_green"}']}} replace
setblock 14 65 13 minecraft:chiseled_stone_bricks
setblock 15 68 13 minecraft:black_wall_banner[facing=west]
setblock 13 65 13 minecraft:spruce_wall_sign[facing=west]{is_waxed:1b,front_text:{messages:['{"text":"Warlock","color":"black","bold":true,"clickEvent":{"action":"run_command","value":"/trigger lwd.pick set 12"}}','{"text":"Sustained magic"}','{"text":""}','{"text":"Click to choose","color":"dark_green"}']}} replace
fill -14 65 -22 -6 65 -22 minecraft:stripped_spruce_wood
fill -14 65 -26 -14 65 -23 minecraft:stripped_spruce_wood
fill -6 65 -26 -6 65 -23 minecraft:stripped_spruce_wood
fill -13 65 -29 -7 65 -29 minecraft:barrel[facing=up]
setblock -12 65 -21 minecraft:spruce_wall_sign[facing=south]{is_waxed:1b,front_text:{messages:['{"text":"Armory","color":"black","bold":true,"clickEvent":{"action":"run_command","value":"/trigger lwd.menu set 10"}}','{"text":"Weapons"}','{"text":""}','{"text":"Click to browse","color":"dark_green"}']}} replace
setblock -8 65 -21 minecraft:spruce_wall_sign[facing=south]{is_waxed:1b,front_text:{messages:['{"text":"Armory","color":"black","bold":true,"clickEvent":{"action":"run_command","value":"/trigger lwd.menu set 11"}}','{"text":"Armour"}','{"text":""}','{"text":"Click to browse","color":"dark_green"}']}} replace
fill 6 65 -22 14 65 -22 minecraft:stripped_spruce_wood
fill 6 65 -26 6 65 -23 minecraft:stripped_spruce_wood
fill 14 65 -26 14 65 -23 minecraft:stripped_spruce_wood
fill 7 65 -29 13 65 -29 minecraft:barrel[facing=up]
setblock 8 65 -21 minecraft:spruce_wall_sign[facing=south]{is_waxed:1b,front_text:{messages:['{"text":"Exchange","color":"black","bold":true,"clickEvent":{"action":"run_command","value":"/trigger lwd.menu set 20"}}','{"text":"Buy"}','{"text":""}','{"text":"Click to browse","color":"dark_green"}']}} replace
setblock 12 65 -21 minecraft:spruce_wall_sign[facing=south]{is_waxed:1b,front_text:{messages:['{"text":"Exchange","color":"black","bold":true,"clickEvent":{"action":"run_command","value":"/trigger lwd.menu set 21"}}','{"text":"Sell"}','{"text":""}','{"text":"Click to browse","color":"dark_green"}']}} replace
fill -3 65 23 -3 67 23 minecraft:dark_oak_log
setblock -3 68 23 minecraft:lantern
setblock -3 67 24 minecraft:dark_oak_wall_sign[facing=south]{is_waxed:1b,front_text:{messages:['{"text":"","clickEvent":{"action":"run_command","value":"/trigger lwd.menu set 1"}}','{"text":"Help","color":"black","bold":true}','{"text":"How it works"}','{"text":""}'],has_glowing_text:1b}} replace
setblock -3 66 24 minecraft:dark_oak_wall_sign[facing=south]{is_waxed:1b,front_text:{messages:['{"text":"","clickEvent":{"action":"run_command","value":"/trigger lwd.menu set 2"}}','{"text":"Journal","color":"black","bold":true}','{"text":"Your quests"}','{"text":""}'],has_glowing_text:1b}} replace
fill 3 65 23 3 67 23 minecraft:dark_oak_log
setblock 3 68 23 minecraft:lantern
setblock 3 67 24 minecraft:dark_oak_wall_sign[facing=south]{is_waxed:1b,front_text:{messages:['{"text":"","clickEvent":{"action":"run_command","value":"/trigger lwd.menu set 3"}}','{"text":"My Marks","color":"black","bold":true}','{"text":"Balance"}','{"text":""}'],has_glowing_text:1b}} replace
setblock 3 66 24 minecraft:dark_oak_wall_sign[facing=south]{is_waxed:1b,front_text:{messages:['{"text":"","clickEvent":{"action":"run_command","value":"/trigger lwd.menu set 4"}}','{"text":"Change","color":"black","bold":true}','{"text":"Calling"}','{"text":"first one free"}'],has_glowing_text:1b}} replace
fill -1 64 -104 1 64 -31 minecraft:dirt_path
setblock -3 65 -34 minecraft:spruce_fence
setblock -3 66 -34 minecraft:lantern
setblock 3 65 -34 minecraft:spruce_fence
setblock 3 66 -34 minecraft:lantern
setblock -3 65 -42 minecraft:spruce_fence
setblock -3 66 -42 minecraft:lantern
setblock 3 65 -42 minecraft:spruce_fence
setblock 3 66 -42 minecraft:lantern
setblock -3 65 -50 minecraft:spruce_fence
setblock -3 66 -50 minecraft:lantern
setblock 3 65 -50 minecraft:spruce_fence
setblock 3 66 -50 minecraft:lantern
setblock -3 65 -58 minecraft:spruce_fence
setblock -3 66 -58 minecraft:lantern
setblock 3 65 -58 minecraft:spruce_fence
setblock 3 66 -58 minecraft:lantern
setblock -3 65 -66 minecraft:spruce_fence
setblock -3 66 -66 minecraft:lantern
setblock 3 65 -66 minecraft:spruce_fence
setblock 3 66 -66 minecraft:lantern
setblock -3 65 -74 minecraft:spruce_fence
setblock -3 66 -74 minecraft:lantern
setblock 3 65 -74 minecraft:spruce_fence
setblock 3 66 -74 minecraft:lantern
setblock -3 65 -82 minecraft:spruce_fence
setblock -3 66 -82 minecraft:lantern
setblock 3 65 -82 minecraft:spruce_fence
setblock 3 66 -82 minecraft:lantern
setblock -3 65 -90 minecraft:spruce_fence
setblock -3 66 -90 minecraft:lantern
setblock 3 65 -90 minecraft:spruce_fence
setblock 3 66 -90 minecraft:lantern
setblock -3 65 -98 minecraft:spruce_fence
setblock -3 66 -98 minecraft:lantern
setblock 3 65 -98 minecraft:spruce_fence
setblock 3 66 -98 minecraft:lantern
fill -27 64 -52 -18 64 -40 minecraft:farmland[moisture=7]
fill -27 65 -52 -18 65 -40 minecraft:wheat[age=7]
fill -23 64 -52 -23 64 -40 minecraft:water
fill -23 65 -52 -23 65 -40 minecraft:air
fill -28 65 -53 -17 65 -53 minecraft:oak_fence
setblock -16 65 -46 minecraft:oak_planks
setblock -15 65 -46 minecraft:oak_wall_sign[facing=east]{is_waxed:1b,front_text:{messages:['{"text":""}','{"text":"Common Field","color":"black","bold":true}','{"text":"Harvest, replant,"}','{"text":"sell at Exchange"}']}} replace
place feature minecraft:oak 19 65 -42
place feature minecraft:oak 25 65 -43
place feature minecraft:oak 21 65 -49
place feature minecraft:oak 27 65 -50
place feature minecraft:oak 19 65 -56
place feature minecraft:oak 26 65 -57
setblock 17 65 -46 minecraft:oak_planks
setblock 16 65 -46 minecraft:oak_wall_sign[facing=west]{is_waxed:1b,front_text:{messages:['{"text":""}','{"text":"Woodlot","color":"black","bold":true}','{"text":"Logs sell at"}','{"text":"the Exchange"}']}} replace
fill -5 64 -115 5 64 -105 minecraft:polished_blackstone_bricks
fill -3 64 -113 3 64 -107 minecraft:polished_blackstone
setblock 0 65 -110 minecraft:chiseled_polished_blackstone
setblock 0 66 -110 minecraft:air
setblock 0 65 -109 minecraft:dark_oak_wall_sign[facing=south]{is_waxed:1b,front_text:{messages:['{"text":"Trial of the","color":"dark_red","bold":true,"clickEvent":{"action":"run_command","value":"/trigger lwd.trial set 1"}}','{"text":"Banner","color":"dark_red","bold":true}','{"text":"Optional siege drill"}','{"text":"Click to begin"}'],has_glowing_text:1b}} replace
fill -7 65 -113 -7 70 -113 minecraft:mossy_stone_bricks
fill -7 65 -107 -7 68 -107 minecraft:mossy_stone_bricks
fill 7 65 -113 7 69 -113 minecraft:mossy_stone_bricks
fill 7 65 -107 7 71 -107 minecraft:mossy_stone_bricks
fill -3 65 -103 -3 67 -103 minecraft:mossy_stone_bricks
fill 3 65 -103 3 69 -103 minecraft:mossy_stone_bricks
fill -4 65 -118 -4 72 -118 minecraft:stone_bricks
fill 4 65 -118 4 72 -118 minecraft:stone_bricks
fill -5 73 -118 5 73 -118 minecraft:chiseled_stone_bricks
setblock -4 74 -118 minecraft:lantern
setblock 4 74 -118 minecraft:lantern
summon minecraft:text_display 0.5 68.2 0.5 {Tags:["lwd.deco"],billboard:"center",alignment:"center",text:'{"text":"The Banner of Beginnings","color":"gold","bold":true}',background:1073741824,transformation:{left_rotation:[0f,0f,0f,1f],right_rotation:[0f,0f,0f,1f],translation:[0f,0f,0f],scale:[1.2f,1.2f,1.2f]}}
summon minecraft:armor_stand -14.5 66 -12.5 {Tags:["lwd.deco"],Invulnerable:1b,NoGravity:1b,ShowArms:1b,NoBasePlate:1b,DisabledSlots:4144959,Rotation:[-90f,0f],CustomName:'{"text":"Fighter","color":"red","bold":true}',CustomNameVisible:1b,ArmorItems:[{},{},{id:"minecraft:iron_chestplate",count:1},{id:"minecraft:iron_helmet",count:1}],HandItems:[{id:"minecraft:iron_sword",count:1},{id:"minecraft:shield",count:1}]}
summon minecraft:armor_stand -14.5 66 -7.5 {Tags:["lwd.deco"],Invulnerable:1b,NoGravity:1b,ShowArms:1b,NoBasePlate:1b,DisabledSlots:4144959,Rotation:[-90f,0f],CustomName:'{"text":"Wizard","color":"blue","bold":true}',CustomNameVisible:1b,ArmorItems:[{},{},{id:"minecraft:leather_chestplate",count:1,components:{"minecraft:dyed_color":{rgb:3361970}}},{id:"minecraft:leather_helmet",count:1,components:{"minecraft:dyed_color":{rgb:3361970}}}],HandItems:[{id:"minecraft:blaze_rod",count:1},{}]}
summon minecraft:armor_stand -14.5 66 -2.5 {Tags:["lwd.deco"],Invulnerable:1b,NoGravity:1b,ShowArms:1b,NoBasePlate:1b,DisabledSlots:4144959,Rotation:[-90f,0f],CustomName:'{"text":"Cleric","color":"yellow","bold":true}',CustomNameVisible:1b,ArmorItems:[{},{},{id:"minecraft:golden_chestplate",count:1},{id:"minecraft:golden_helmet",count:1}],HandItems:[{id:"minecraft:mace",count:1},{}]}
summon minecraft:armor_stand -14.5 66 3.5 {Tags:["lwd.deco"],Invulnerable:1b,NoGravity:1b,ShowArms:1b,NoBasePlate:1b,DisabledSlots:4144959,Rotation:[-90f,0f],CustomName:'{"text":"Rogue","color":"gray","bold":true}',CustomNameVisible:1b,ArmorItems:[{},{},{id:"minecraft:leather_chestplate",count:1,components:{"minecraft:dyed_color":{rgb:1908001}}},{id:"minecraft:leather_helmet",count:1,components:{"minecraft:dyed_color":{rgb:1908001}}}],HandItems:[{id:"minecraft:iron_sword",count:1},{id:"minecraft:iron_sword",count:1}]}
summon minecraft:armor_stand -14.5 66 8.5 {Tags:["lwd.deco"],Invulnerable:1b,NoGravity:1b,ShowArms:1b,NoBasePlate:1b,DisabledSlots:4144959,Rotation:[-90f,0f],CustomName:'{"text":"Barbarian","color":"gold","bold":true}',CustomNameVisible:1b,ArmorItems:[{},{},{id:"minecraft:chainmail_chestplate",count:1},{}],HandItems:[{id:"minecraft:iron_axe",count:1},{}]}
summon minecraft:armor_stand -14.5 66 13.5 {Tags:["lwd.deco"],Invulnerable:1b,NoGravity:1b,ShowArms:1b,NoBasePlate:1b,DisabledSlots:4144959,Rotation:[-90f,0f],CustomName:'{"text":"Bard","color":"light_purple","bold":true}',CustomNameVisible:1b,ArmorItems:[{},{},{id:"minecraft:leather_chestplate",count:1,components:{"minecraft:dyed_color":{rgb:13061821}}},{}],HandItems:[{id:"minecraft:goat_horn",count:1},{}]}
summon minecraft:armor_stand 14.5 66 -12.5 {Tags:["lwd.deco"],Invulnerable:1b,NoGravity:1b,ShowArms:1b,NoBasePlate:1b,DisabledSlots:4144959,Rotation:[90f,0f],CustomName:'{"text":"Druid","color":"dark_green","bold":true}',CustomNameVisible:1b,ArmorItems:[{},{},{id:"minecraft:leather_chestplate",count:1,components:{"minecraft:dyed_color":{rgb:6192150}}},{}],HandItems:[{id:"minecraft:oak_sapling",count:1},{}]}
summon minecraft:armor_stand 14.5 66 -7.5 {Tags:["lwd.deco"],Invulnerable:1b,NoGravity:1b,ShowArms:1b,NoBasePlate:1b,DisabledSlots:4144959,Rotation:[90f,0f],CustomName:'{"text":"Monk","color":"aqua","bold":true}',CustomNameVisible:1b,ArmorItems:[{},{},{id:"minecraft:leather_chestplate",count:1,components:{"minecraft:dyed_color":{rgb:8606770}}},{}],HandItems:[{},{}]}
summon minecraft:armor_stand 14.5 66 -2.5 {Tags:["lwd.deco"],Invulnerable:1b,NoGravity:1b,ShowArms:1b,NoBasePlate:1b,DisabledSlots:4144959,Rotation:[90f,0f],CustomName:'{"text":"Paladin","color":"white","bold":true}',CustomNameVisible:1b,ArmorItems:[{},{},{id:"minecraft:iron_chestplate",count:1},{id:"minecraft:golden_helmet",count:1}],HandItems:[{id:"minecraft:iron_sword",count:1},{id:"minecraft:shield",count:1}]}
summon minecraft:armor_stand 14.5 66 3.5 {Tags:["lwd.deco"],Invulnerable:1b,NoGravity:1b,ShowArms:1b,NoBasePlate:1b,DisabledSlots:4144959,Rotation:[90f,0f],CustomName:'{"text":"Ranger","color":"green","bold":true}',CustomNameVisible:1b,ArmorItems:[{},{},{id:"minecraft:leather_chestplate",count:1,components:{"minecraft:dyed_color":{rgb:5470243}}},{}],HandItems:[{id:"minecraft:bow",count:1},{}]}
summon minecraft:armor_stand 14.5 66 8.5 {Tags:["lwd.deco"],Invulnerable:1b,NoGravity:1b,ShowArms:1b,NoBasePlate:1b,DisabledSlots:4144959,Rotation:[90f,0f],CustomName:'{"text":"Sorcerer","color":"dark_purple","bold":true}',CustomNameVisible:1b,ArmorItems:[{},{},{id:"minecraft:leather_chestplate",count:1,components:{"minecraft:dyed_color":{rgb:8339378}}},{}],HandItems:[{id:"minecraft:fire_charge",count:1},{}]}
summon minecraft:armor_stand 14.5 66 13.5 {Tags:["lwd.deco"],Invulnerable:1b,NoGravity:1b,ShowArms:1b,NoBasePlate:1b,DisabledSlots:4144959,Rotation:[90f,0f],CustomName:'{"text":"Warlock","color":"dark_gray","bold":true}',CustomNameVisible:1b,ArmorItems:[{},{},{id:"minecraft:leather_chestplate",count:1,components:{"minecraft:dyed_color":{rgb:1973019}}},{}],HandItems:[{id:"minecraft:ender_eye",count:1},{}]}
summon minecraft:text_display -12.5 70 0.5 {Tags:["lwd.deco"],billboard:"center",alignment:"center",text:'{"text":"Choose your Calling","color":"aqua"}',background:1073741824,transformation:{left_rotation:[0f,0f,0f,1f],right_rotation:[0f,0f,0f,1f],translation:[0f,0f,0f],scale:[1.4f,1.4f,1.4f]}}
summon minecraft:text_display 13.5 70 0.5 {Tags:["lwd.deco"],billboard:"center",alignment:"center",text:'{"text":"Choose your Calling","color":"aqua"}',background:1073741824,transformation:{left_rotation:[0f,0f,0f,1f],right_rotation:[0f,0f,0f,1f],translation:[0f,0f,0f],scale:[1.4f,1.4f,1.4f]}}
summon minecraft:villager -10.5 65 -24.5 {Tags:["lwd.deco"],NoAI:1b,Invulnerable:1b,Silent:1b,PersistenceRequired:1b,Rotation:[0f,0f],CustomName:'{"text":"Armory Keeper","color":"red"}',CustomNameVisible:1b,VillagerData:{type:"minecraft:plains",profession:"minecraft:weaponsmith",level:5},Offers:{Recipes:[]}}
summon minecraft:item_frame -13 67 -29 {Tags:["lwd.deco"],Facing:3b,Fixed:1b,Invulnerable:1b,Item:{id:"minecraft:iron_sword",count:1}}
summon minecraft:item_frame -12 67 -29 {Tags:["lwd.deco"],Facing:3b,Fixed:1b,Invulnerable:1b,Item:{id:"minecraft:bow",count:1}}
summon minecraft:item_frame -11 67 -29 {Tags:["lwd.deco"],Facing:3b,Fixed:1b,Invulnerable:1b,Item:{id:"minecraft:shield",count:1}}
summon minecraft:item_frame -10 67 -29 {Tags:["lwd.deco"],Facing:3b,Fixed:1b,Invulnerable:1b,Item:{id:"minecraft:mace",count:1}}
summon minecraft:item_frame -9 67 -29 {Tags:["lwd.deco"],Facing:3b,Fixed:1b,Invulnerable:1b,Item:{id:"minecraft:iron_axe",count:1}}
summon minecraft:item_frame -8 67 -29 {Tags:["lwd.deco"],Facing:3b,Fixed:1b,Invulnerable:1b,Item:{id:"minecraft:crossbow",count:1}}
summon minecraft:text_display -9.5 69.5 -22.5 {Tags:["lwd.deco"],billboard:"center",alignment:"center",text:'{"text":"Armory","color":"red","bold":true}',background:1073741824,transformation:{left_rotation:[0f,0f,0f,1f],right_rotation:[0f,0f,0f,1f],translation:[0f,0f,0f],scale:[2f,2f,2f]}}
summon minecraft:villager 10.5 65 -24.5 {Tags:["lwd.deco"],NoAI:1b,Invulnerable:1b,Silent:1b,PersistenceRequired:1b,Rotation:[0f,0f],CustomName:'{"text":"Exchange Keeper","color":"green"}',CustomNameVisible:1b,VillagerData:{type:"minecraft:plains",profession:"minecraft:mason",level:5},Offers:{Recipes:[]}}
summon minecraft:item_frame 7 67 -29 {Tags:["lwd.deco"],Facing:3b,Fixed:1b,Invulnerable:1b,Item:{id:"minecraft:diamond",count:1}}
summon minecraft:item_frame 8 67 -29 {Tags:["lwd.deco"],Facing:3b,Fixed:1b,Invulnerable:1b,Item:{id:"minecraft:coal",count:1}}
summon minecraft:item_frame 9 67 -29 {Tags:["lwd.deco"],Facing:3b,Fixed:1b,Invulnerable:1b,Item:{id:"minecraft:iron_ingot",count:1}}
summon minecraft:item_frame 10 67 -29 {Tags:["lwd.deco"],Facing:3b,Fixed:1b,Invulnerable:1b,Item:{id:"minecraft:wheat",count:1}}
summon minecraft:item_frame 11 67 -29 {Tags:["lwd.deco"],Facing:3b,Fixed:1b,Invulnerable:1b,Item:{id:"minecraft:oak_log",count:1}}
summon minecraft:item_frame 12 67 -29 {Tags:["lwd.deco"],Facing:3b,Fixed:1b,Invulnerable:1b,Item:{id:"minecraft:redstone",count:1}}
summon minecraft:text_display 10.5 69.5 -22.5 {Tags:["lwd.deco"],billboard:"center",alignment:"center",text:'{"text":"Exchange","color":"green","bold":true}',background:1073741824,transformation:{left_rotation:[0f,0f,0f,1f],right_rotation:[0f,0f,0f,1f],translation:[0f,0f,0f],scale:[2f,2f,2f]}}
summon minecraft:text_display 0.5 68.5 23.5 {Tags:["lwd.deco"],billboard:"center",alignment:"center",text:'{"text":"Welcome, Wayfarer","color":"gold"}',background:1073741824,transformation:{left_rotation:[0f,0f,0f,1f],right_rotation:[0f,0f,0f,1f],translation:[0f,0f,0f],scale:[1.5f,1.5f,1.5f]}}
summon minecraft:text_display 0.5 75 -117.5 {Tags:["lwd.deco"],billboard:"center",alignment:"center",text:'{"text":"The Threshold","color":"gold","bold":true}',background:1073741824,transformation:{left_rotation:[0f,0f,0f,1f],right_rotation:[0f,0f,0f,1f],translation:[0f,0f,0f],scale:[2.5f,2.5f,2.5f]}}
summon minecraft:text_display 0.5 68.5 -109.5 {Tags:["lwd.deco"],billboard:"center",alignment:"center",text:'{"text":"Plant the Banner here","color":"yellow"}',background:1073741824,transformation:{left_rotation:[0f,0f,0f,1f],right_rotation:[0f,0f,0f,1f],translation:[0f,0f,0f],scale:[1.2f,1.2f,1.2f]}}
scoreboard players set #built lwd.data 1
