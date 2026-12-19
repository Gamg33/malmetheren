setblock ~0 ~0 ~0 minecraft:polished_blackstone_bricks
setblock ~-1 ~0 ~-1 minecraft:polished_blackstone_wall
setblock ~1 ~0 ~-1 minecraft:polished_blackstone_wall
setblock ~-1 ~0 ~1 minecraft:polished_blackstone_wall
setblock ~1 ~0 ~1 minecraft:polished_blackstone_wall
setblock ~0 ~1 ~0 minecraft:polished_blackstone_bricks
setblock ~0 ~2 ~0 minecraft:chiseled_polished_blackstone
setblock ~0 ~3 ~0 minecraft:amethyst_block
setblock ~0 ~0 ~-1 minecraft:amethyst_cluster[facing=up]
setblock ~0 ~0 ~1 minecraft:amethyst_cluster[facing=up]
setblock ~-1 ~0 ~0 minecraft:amethyst_cluster[facing=up]
setblock ~1 ~0 ~0 minecraft:amethyst_cluster[facing=up]
summon minecraft:item_display ~ ~4.3 ~ {Tags:["lwt.part","lwt.head","lwt.newpart","lwt.spin"],item:{id:"minecraft:amethyst_shard",count:1},item_display:"fixed",teleport_duration:3,transformation:{left_rotation:[0f,0f,0f,1f],right_rotation:[0f,0f,0f,1f],translation:[0f,0f,0f],scale:[1.0f,1.0f,1.0f]}}
summon minecraft:text_display ~ ~5.4 ~ {Tags:["lwt.part","lwt.label","lwt.newpart"],billboard:"center",alignment:"center",background:1073741824,text:'{"text":"","extra":[{"text":"Arcane Obelisk ","color":"light_purple","bold":true},{"text":"III","color":"white"}]}'}
