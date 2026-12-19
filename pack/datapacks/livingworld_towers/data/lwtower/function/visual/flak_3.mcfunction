setblock ~0 ~0 ~0 minecraft:deepslate_tiles
setblock ~-1 ~0 ~-1 minecraft:deepslate_tile_wall
setblock ~-1 ~1 ~-1 minecraft:soul_lantern
setblock ~1 ~0 ~-1 minecraft:deepslate_tile_wall
setblock ~1 ~1 ~-1 minecraft:soul_lantern
setblock ~-1 ~0 ~1 minecraft:deepslate_tile_wall
setblock ~-1 ~1 ~1 minecraft:soul_lantern
setblock ~1 ~0 ~1 minecraft:deepslate_tile_wall
setblock ~1 ~1 ~1 minecraft:soul_lantern
setblock ~0 ~1 ~0 minecraft:polished_deepslate
setblock ~0 ~2 ~0 minecraft:iron_bars
summon minecraft:item_display ~ ~3.2 ~ {Tags:["lwt.part","lwt.head","lwt.newpart"],item:{id:"minecraft:firework_rocket",count:1},item_display:"fixed",teleport_duration:3,transformation:{left_rotation:[0f,0f,0f,1f],right_rotation:[0f,0f,0f,1f],translation:[0f,0f,0f],scale:[1.0f,1.0f,1.0f]}}
summon minecraft:text_display ~ ~4.3 ~ {Tags:["lwt.part","lwt.label","lwt.newpart"],billboard:"center",alignment:"center",background:1073741824,text:'{"text":"","extra":[{"text":"Flak Lantern ","color":"red","bold":true},{"text":"III","color":"white"}]}'}
