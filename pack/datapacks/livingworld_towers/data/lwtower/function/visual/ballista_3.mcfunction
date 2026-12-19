setblock ~0 ~0 ~0 minecraft:polished_andesite
setblock ~0 ~0 ~-1 minecraft:spruce_slab
setblock ~0 ~0 ~1 minecraft:spruce_slab
setblock ~-1 ~0 ~0 minecraft:spruce_slab
setblock ~1 ~0 ~0 minecraft:spruce_slab
setblock ~-1 ~0 ~-1 minecraft:stone_brick_wall
setblock ~-1 ~1 ~-1 minecraft:soul_lantern
setblock ~1 ~0 ~-1 minecraft:stone_brick_wall
setblock ~1 ~1 ~-1 minecraft:soul_lantern
setblock ~-1 ~0 ~1 minecraft:stone_brick_wall
setblock ~-1 ~1 ~1 minecraft:soul_lantern
setblock ~1 ~0 ~1 minecraft:stone_brick_wall
setblock ~1 ~1 ~1 minecraft:soul_lantern
setblock ~0 ~1 ~0 minecraft:stripped_spruce_log
summon minecraft:item_display ~ ~2.4 ~ {Tags:["lwt.part","lwt.head","lwt.newpart"],item:{id:"minecraft:crossbow",count:1,components:{"minecraft:charged_projectiles":[{id:"minecraft:arrow",count:1}]}},item_display:"fixed",teleport_duration:3,transformation:{left_rotation:[0f,0f,0f,1f],right_rotation:[0f,0f,0f,1f],translation:[0f,0f,0f],scale:[1.3f,1.3f,1.3f]}}
summon minecraft:text_display ~ ~3.6 ~ {Tags:["lwt.part","lwt.label","lwt.newpart"],billboard:"center",alignment:"center",background:1073741824,text:'{"text":"","extra":[{"text":"Ballista ","color":"gold","bold":true},{"text":"III","color":"white"}]}'}
