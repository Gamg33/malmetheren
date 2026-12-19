setblock ~-1 ~0 ~-1 minecraft:spruce_log
setblock ~-1 ~1 ~-1 minecraft:spruce_log
setblock ~-1 ~2 ~-1 minecraft:spruce_log
setblock ~-1 ~3 ~-1 minecraft:spruce_log
setblock ~1 ~0 ~-1 minecraft:spruce_log
setblock ~1 ~1 ~-1 minecraft:spruce_log
setblock ~1 ~2 ~-1 minecraft:spruce_log
setblock ~1 ~3 ~-1 minecraft:spruce_log
setblock ~-1 ~0 ~1 minecraft:spruce_log
setblock ~-1 ~1 ~1 minecraft:spruce_log
setblock ~-1 ~2 ~1 minecraft:spruce_log
setblock ~-1 ~3 ~1 minecraft:spruce_log
setblock ~1 ~0 ~1 minecraft:spruce_log
setblock ~1 ~1 ~1 minecraft:spruce_log
setblock ~1 ~2 ~1 minecraft:spruce_log
setblock ~1 ~3 ~1 minecraft:spruce_log
fill ~-1 ~4 ~-1 ~1 ~4 ~1 minecraft:spruce_slab
setblock ~0 ~0 ~0 minecraft:hay_block
setblock ~-1 ~5 ~-1 minecraft:soul_lantern
setblock ~1 ~5 ~-1 minecraft:soul_lantern
setblock ~-1 ~5 ~1 minecraft:soul_lantern
setblock ~1 ~5 ~1 minecraft:soul_lantern
setblock ~0 ~4 ~0 minecraft:soul_campfire
summon minecraft:item_display ~ ~5.0 ~ {Tags:["lwt.part","lwt.head","lwt.newpart","lwt.spin"],item:{id:"minecraft:spyglass",count:1},item_display:"fixed",teleport_duration:3,transformation:{left_rotation:[0f,0f,0f,1f],right_rotation:[0f,0f,0f,1f],translation:[0f,0f,0f],scale:[1.4f,1.4f,1.4f]}}
summon minecraft:text_display ~ ~6.3 ~ {Tags:["lwt.part","lwt.label","lwt.newpart"],billboard:"center",alignment:"center",background:1073741824,text:'{"text":"","extra":[{"text":"Watchtower ","color":"green","bold":true},{"text":"III","color":"white"}]}'}
