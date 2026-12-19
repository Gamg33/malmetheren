setblock ~0 ~0 ~0 minecraft:quartz_block
setblock ~-1 ~0 ~-1 minecraft:quartz_slab
setblock ~1 ~0 ~-1 minecraft:quartz_slab
setblock ~-1 ~0 ~1 minecraft:quartz_slab
setblock ~1 ~0 ~1 minecraft:quartz_slab
setblock ~0 ~1 ~0 minecraft:quartz_pillar
setblock ~0 ~2 ~0 minecraft:quartz_pillar
setblock ~0 ~3 ~0 minecraft:sea_lantern
setblock ~0 ~0 ~-1 minecraft:prismarine_wall
setblock ~0 ~0 ~1 minecraft:prismarine_wall
setblock ~-1 ~0 ~0 minecraft:prismarine_wall
setblock ~1 ~0 ~0 minecraft:prismarine_wall
summon minecraft:item_display ~ ~4.2 ~ {Tags:["lwt.part","lwt.head","lwt.newpart","lwt.spin"],item:{id:"minecraft:heart_of_the_sea",count:1},item_display:"fixed",teleport_duration:3,transformation:{left_rotation:[0f,0f,0f,1f],right_rotation:[0f,0f,0f,1f],translation:[0f,0f,0f],scale:[1.0f,1.0f,1.0f]}}
summon minecraft:text_display ~ ~5.2 ~ {Tags:["lwt.part","lwt.label","lwt.newpart"],billboard:"center",alignment:"center",background:1073741824,text:'{"text":"","extra":[{"text":"Ward Pylon ","color":"aqua","bold":true},{"text":"II","color":"white"}]}'}
