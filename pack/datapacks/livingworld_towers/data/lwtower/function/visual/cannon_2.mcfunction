fill ~-1 ~ ~-1 ~1 ~ ~1 minecraft:polished_deepslate
setblock ~-1 ~1 ~-1 minecraft:deepslate_tile_wall
setblock ~1 ~1 ~-1 minecraft:deepslate_tile_wall
setblock ~-1 ~1 ~1 minecraft:deepslate_tile_wall
setblock ~1 ~1 ~1 minecraft:deepslate_tile_wall
setblock ~0 ~1 ~0 minecraft:smooth_stone_slab
setblock ~0 ~0 ~-1 minecraft:chiseled_deepslate
setblock ~0 ~0 ~1 minecraft:chiseled_deepslate
setblock ~-1 ~0 ~0 minecraft:chiseled_deepslate
setblock ~1 ~0 ~0 minecraft:chiseled_deepslate
summon minecraft:item_display ~ ~1.9 ~ {Tags:["lwt.part","lwt.head","lwt.newpart"],item:{id:"minecraft:spyglass",count:1},item_display:"fixed",teleport_duration:3,transformation:{left_rotation:[0f,0f,0f,1f],right_rotation:[0f,0f,0f,1f],translation:[0f,0f,0f],scale:[2.6f,2.6f,2.6f]}}
summon minecraft:text_display ~ ~3.6 ~ {Tags:["lwt.part","lwt.label","lwt.newpart"],billboard:"center",alignment:"center",background:1073741824,text:'{"text":"","extra":[{"text":"Heavy Cannon ","color":"dark_red","bold":true},{"text":"II","color":"white"}]}'}
