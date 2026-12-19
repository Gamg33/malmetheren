# Tower test range: one walled lane, 8 free build pads, a Range Keeper the foes walk to. Idempotent.
kill @e[tag=lwt.rdeco]
kill @e[type=minecraft:marker,tag=lwt.rpad]
fill 286 65 -48 314 75 44 minecraft:air
fill 286 64 -48 314 64 44 minecraft:grass_block
fill 298 64 -46 302 64 34 minecraft:dirt_path
# lane walls (1.5 high: foes cannot hop them, players on the raised pads can see over)
fill 297 65 -47 297 65 32 minecraft:stone_brick_wall
fill 303 65 -47 303 65 32 minecraft:stone_brick_wall
fill 297 65 -47 303 65 -47 minecraft:stone_brick_wall
# keeper courtyard
fill 296 65 32 304 66 41 minecraft:stone_bricks hollow
fill 297 65 33 303 66 40 minecraft:air
fill 298 65 32 302 66 32 minecraft:air
fill 297 64 33 303 64 40 minecraft:mossy_stone_bricks
setblock 288 71 -46 minecraft:light[level=15]
setblock 288 71 -40 minecraft:light[level=15]
setblock 288 71 -34 minecraft:light[level=15]
setblock 288 71 -28 minecraft:light[level=15]
setblock 288 71 -22 minecraft:light[level=15]
setblock 288 71 -16 minecraft:light[level=15]
setblock 288 71 -10 minecraft:light[level=15]
setblock 288 71 -4 minecraft:light[level=15]
setblock 288 71 2 minecraft:light[level=15]
setblock 288 71 8 minecraft:light[level=15]
setblock 288 71 14 minecraft:light[level=15]
setblock 288 71 20 minecraft:light[level=15]
setblock 288 71 26 minecraft:light[level=15]
setblock 288 71 32 minecraft:light[level=15]
setblock 288 71 38 minecraft:light[level=15]
setblock 294 71 -46 minecraft:light[level=15]
setblock 294 71 -40 minecraft:light[level=15]
setblock 294 71 -34 minecraft:light[level=15]
setblock 294 71 -28 minecraft:light[level=15]
setblock 294 71 -22 minecraft:light[level=15]
setblock 294 71 -16 minecraft:light[level=15]
setblock 294 71 -10 minecraft:light[level=15]
setblock 294 71 -4 minecraft:light[level=15]
setblock 294 71 2 minecraft:light[level=15]
setblock 294 71 8 minecraft:light[level=15]
setblock 294 71 14 minecraft:light[level=15]
setblock 294 71 20 minecraft:light[level=15]
setblock 294 71 26 minecraft:light[level=15]
setblock 294 71 32 minecraft:light[level=15]
setblock 294 71 38 minecraft:light[level=15]
setblock 300 71 -46 minecraft:light[level=15]
setblock 300 71 -40 minecraft:light[level=15]
setblock 300 71 -34 minecraft:light[level=15]
setblock 300 71 -28 minecraft:light[level=15]
setblock 300 71 -22 minecraft:light[level=15]
setblock 300 71 -16 minecraft:light[level=15]
setblock 300 71 -10 minecraft:light[level=15]
setblock 300 71 -4 minecraft:light[level=15]
setblock 300 71 2 minecraft:light[level=15]
setblock 300 71 8 minecraft:light[level=15]
setblock 300 71 14 minecraft:light[level=15]
setblock 300 71 20 minecraft:light[level=15]
setblock 300 71 26 minecraft:light[level=15]
setblock 300 71 32 minecraft:light[level=15]
setblock 300 71 38 minecraft:light[level=15]
setblock 306 71 -46 minecraft:light[level=15]
setblock 306 71 -40 minecraft:light[level=15]
setblock 306 71 -34 minecraft:light[level=15]
setblock 306 71 -28 minecraft:light[level=15]
setblock 306 71 -22 minecraft:light[level=15]
setblock 306 71 -16 minecraft:light[level=15]
setblock 306 71 -10 minecraft:light[level=15]
setblock 306 71 -4 minecraft:light[level=15]
setblock 306 71 2 minecraft:light[level=15]
setblock 306 71 8 minecraft:light[level=15]
setblock 306 71 14 minecraft:light[level=15]
setblock 306 71 20 minecraft:light[level=15]
setblock 306 71 26 minecraft:light[level=15]
setblock 306 71 32 minecraft:light[level=15]
setblock 306 71 38 minecraft:light[level=15]
setblock 312 71 -46 minecraft:light[level=15]
setblock 312 71 -40 minecraft:light[level=15]
setblock 312 71 -34 minecraft:light[level=15]
setblock 312 71 -28 minecraft:light[level=15]
setblock 312 71 -22 minecraft:light[level=15]
setblock 312 71 -16 minecraft:light[level=15]
setblock 312 71 -10 minecraft:light[level=15]
setblock 312 71 -4 minecraft:light[level=15]
setblock 312 71 2 minecraft:light[level=15]
setblock 312 71 8 minecraft:light[level=15]
setblock 312 71 14 minecraft:light[level=15]
setblock 312 71 20 minecraft:light[level=15]
setblock 312 71 26 minecraft:light[level=15]
setblock 312 71 32 minecraft:light[level=15]
setblock 312 71 38 minecraft:light[level=15]
fill 293 64 -25 295 65 -23 minecraft:polished_andesite
setblock 294 65 -24 minecraft:chiseled_stone_bricks
summon minecraft:marker 294.5 66 -24.5 {Tags:["lwt.pad","lwt.rpad","lwt.free","lwt.pad.1"]}
setblock 292 65 -24 minecraft:oak_stairs[facing=east]
fill 293 64 -11 295 65 -9 minecraft:polished_andesite
setblock 294 65 -10 minecraft:chiseled_stone_bricks
summon minecraft:marker 294.5 66 -10.5 {Tags:["lwt.pad","lwt.rpad","lwt.free","lwt.pad.2"]}
setblock 292 65 -10 minecraft:oak_stairs[facing=east]
fill 293 64 3 295 65 5 minecraft:polished_andesite
setblock 294 65 4 minecraft:chiseled_stone_bricks
summon minecraft:marker 294.5 66 4.5 {Tags:["lwt.pad","lwt.rpad","lwt.free","lwt.pad.3"]}
setblock 292 65 4 minecraft:oak_stairs[facing=east]
fill 293 64 17 295 65 19 minecraft:polished_andesite
setblock 294 65 18 minecraft:chiseled_stone_bricks
summon minecraft:marker 294.5 66 18.5 {Tags:["lwt.pad","lwt.rpad","lwt.free","lwt.pad.4"]}
setblock 292 65 18 minecraft:oak_stairs[facing=east]
fill 305 64 -25 307 65 -23 minecraft:polished_andesite
setblock 306 65 -24 minecraft:chiseled_stone_bricks
summon minecraft:marker 306.5 66 -24.5 {Tags:["lwt.pad","lwt.rpad","lwt.free","lwt.pad.5"]}
setblock 308 65 -24 minecraft:oak_stairs[facing=west]
fill 305 64 -11 307 65 -9 minecraft:polished_andesite
setblock 306 65 -10 minecraft:chiseled_stone_bricks
summon minecraft:marker 306.5 66 -10.5 {Tags:["lwt.pad","lwt.rpad","lwt.free","lwt.pad.6"]}
setblock 308 65 -10 minecraft:oak_stairs[facing=west]
fill 305 64 3 307 65 5 minecraft:polished_andesite
setblock 306 65 4 minecraft:chiseled_stone_bricks
summon minecraft:marker 306.5 66 4.5 {Tags:["lwt.pad","lwt.rpad","lwt.free","lwt.pad.7"]}
setblock 308 65 4 minecraft:oak_stairs[facing=west]
fill 305 64 17 307 65 19 minecraft:polished_andesite
setblock 306 65 18 minecraft:chiseled_stone_bricks
summon minecraft:marker 306.5 66 18.5 {Tags:["lwt.pad","lwt.rpad","lwt.free","lwt.pad.8"]}
setblock 308 65 18 minecraft:oak_stairs[facing=west]
fill 287 64 -3 289 64 3 minecraft:spruce_planks
summon minecraft:text_display 288.5 68.3 0.5 {Tags:["lwt.rdeco"],billboard:"center",alignment:"center",background:1073741824,text:'{"text":"Tower Test Range","color":"aqua","bold":true}',transformation:{left_rotation:[0f,0f,0f,1f],right_rotation:[0f,0f,0f,1f],translation:[0f,0f,0f],scale:[1.6f,1.6f,1.6f]}}
summon minecraft:text_display 288.5 67.5 0.5 {Tags:["lwt.rdeco"],billboard:"center",alignment:"center",background:1073741824,text:'{"text":"Building is free here. Stand on a pad to build.","color":"gray"}'}
setblock 287 65 -2 minecraft:oak_sign[rotation=12]{is_waxed:1b,front_text:{messages:['{"text":"Spawn a","color":"dark_blue","clickEvent":{"action":"run_command","value":"/trigger lwt.act set 10"}}','{"text":"test wave","color":"black"}','{"text":"","color":"black"}','{"text":"(13 foes)","color":"black"}']}} replace
setblock 287 65 -1 minecraft:oak_sign[rotation=12]{is_waxed:1b,front_text:{messages:['{"text":"Clear","color":"dark_blue","clickEvent":{"action":"run_command","value":"/trigger lwt.act set 11"}}','{"text":"all foes","color":"black"}','{"text":"","color":"black"}','{"text":"","color":"black"}']}} replace
setblock 287 65 0 minecraft:oak_sign[rotation=12]{is_waxed:1b,front_text:{messages:['{"text":"Remove","color":"dark_blue","clickEvent":{"action":"run_command","value":"/trigger lwt.act set 12"}}','{"text":"range towers","color":"black"}','{"text":"","color":"black"}','{"text":"","color":"black"}']}} replace
setblock 287 65 1 minecraft:oak_sign[rotation=12]{is_waxed:1b,front_text:{messages:['{"text":"Help","color":"dark_blue","clickEvent":{"action":"run_command","value":"/trigger lwt.act set 6"}}','{"text":"","color":"black"}','{"text":"","color":"black"}','{"text":"","color":"black"}']}} replace
setblock 287 65 2 minecraft:oak_sign[rotation=12]{is_waxed:1b,front_text:{messages:['{"text":"Back to","color":"dark_blue","clickEvent":{"action":"run_command","value":"/trigger lwt.act set 21"}}','{"text":"the Hall","color":"black"}','{"text":"","color":"black"}','{"text":"","color":"black"}']}} replace
summon minecraft:villager 300.5 65 37.5 {Tags:["lwt.rdeco","lwt.rkeeper"],NoAI:1b,Silent:1b,Invulnerable:1b,PersistenceRequired:1b,CustomName:'{"text":"Range Keeper","color":"aqua"}',CustomNameVisible:1b,VillagerData:{type:"minecraft:plains",profession:"minecraft:cartographer",level:5},Offers:{Recipes:[]}}
function lwtower:pads/refresh
scoreboard players set #rbuilt lwt.data 1
say [lwtower] range built
