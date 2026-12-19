setblock ~0 ~0 ~0 minecraft:cobblestone
setblock ~0 ~0 ~-1 minecraft:cobblestone_slab
setblock ~0 ~0 ~1 minecraft:cobblestone_slab
setblock ~-1 ~0 ~0 minecraft:cobblestone_slab
setblock ~1 ~0 ~0 minecraft:cobblestone_slab
setblock ~-1 ~0 ~-1 minecraft:mossy_cobblestone_wall
setblock ~-1 ~1 ~-1 minecraft:soul_lantern
setblock ~1 ~0 ~-1 minecraft:mossy_cobblestone_wall
setblock ~1 ~1 ~-1 minecraft:soul_lantern
setblock ~-1 ~0 ~1 minecraft:mossy_cobblestone_wall
setblock ~-1 ~1 ~1 minecraft:soul_lantern
setblock ~1 ~0 ~1 minecraft:mossy_cobblestone_wall
setblock ~1 ~1 ~1 minecraft:soul_lantern
setblock ~0 ~1 ~0 minecraft:oak_log
summon minecraft:item_display ~ ~2.2 ~ {Tags:["lwt.part","lwt.head","lwt.newpart"],item:{id:"minecraft:dispenser",count:1},item_display:"fixed",teleport_duration:3,transformation:{left_rotation:[0f,0f,0f,1f],right_rotation:[0f,0f,0f,1f],translation:[0f,0f,0f],scale:[0.7f,0.7f,0.7f]}}
summon minecraft:text_display ~ ~3.6 ~ {Tags:["lwt.part","lwt.label","lwt.newpart"],billboard:"center",alignment:"center",background:1073741824,text:'{"text":"","extra":[{"text":"Repeater ","color":"yellow","bold":true},{"text":"III","color":"white"}]}'}
