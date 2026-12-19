# generated: one check per armed landmark, once a second
schedule function lwq:tick 20t replace
execute as @a[tag=lwq.in.barrow_of_oaths] at @s unless entity @e[type=marker,tag=lwq.site.barrow_of_oaths,distance=..40] run tag @s remove lwq.in.barrow_of_oaths
execute as @e[type=marker,tag=lwq.site.barrow_of_oaths] at @s as @a[distance=..28,tag=!lwq.in.barrow_of_oaths,gamemode=!spectator] at @s run function lwq:site/barrow_of_oaths/found
execute as @a[tag=lwq.in.bell_beneath_the_mire] at @s unless entity @e[type=marker,tag=lwq.site.bell_beneath_the_mire,distance=..52] run tag @s remove lwq.in.bell_beneath_the_mire
execute as @e[type=marker,tag=lwq.site.bell_beneath_the_mire] at @s as @a[distance=..40,tag=!lwq.in.bell_beneath_the_mire,gamemode=!spectator] at @s run function lwq:site/bell_beneath_the_mire/found
execute as @a[tag=lwq.in.buried_foundry] at @s unless entity @e[type=marker,tag=lwq.site.buried_foundry,distance=..44] run tag @s remove lwq.in.buried_foundry
execute as @e[type=marker,tag=lwq.site.buried_foundry] at @s as @a[distance=..32,tag=!lwq.in.buried_foundry,gamemode=!spectator] at @s run function lwq:site/buried_foundry/found
execute as @a[tag=lwq.in.cathedral_of_the_rift] at @s unless entity @e[type=marker,tag=lwq.site.cathedral_of_the_rift,distance=..68] run tag @s remove lwq.in.cathedral_of_the_rift
execute as @e[type=marker,tag=lwq.site.cathedral_of_the_rift] at @s as @a[distance=..56,tag=!lwq.in.cathedral_of_the_rift,gamemode=!spectator] at @s run function lwq:site/cathedral_of_the_rift/found
execute as @a[tag=lwq.in.chamber_of_the_ember] at @s unless entity @e[type=marker,tag=lwq.site.chamber_of_the_ember,distance=..40] run tag @s remove lwq.in.chamber_of_the_ember
execute as @e[type=marker,tag=lwq.site.chamber_of_the_ember] at @s as @a[distance=..28,tag=!lwq.in.chamber_of_the_ember,gamemode=!spectator] at @s run function lwq:site/chamber_of_the_ember/found
execute as @a[tag=lwq.in.cinderforge_hall] at @s unless entity @e[type=marker,tag=lwq.site.cinderforge_hall,distance=..48] run tag @s remove lwq.in.cinderforge_hall
execute as @e[type=marker,tag=lwq.site.cinderforge_hall] at @s as @a[distance=..36,tag=!lwq.in.cinderforge_hall,gamemode=!spectator] at @s run function lwq:site/cinderforge_hall/found
execute as @a[tag=lwq.in.citadel_of_dawn] at @s unless entity @e[type=marker,tag=lwq.site.citadel_of_dawn,distance=..108] run tag @s remove lwq.in.citadel_of_dawn
execute as @e[type=marker,tag=lwq.site.citadel_of_dawn] at @s as @a[distance=..96,tag=!lwq.in.citadel_of_dawn,gamemode=!spectator] at @s run function lwq:site/citadel_of_dawn/found
execute as @a[tag=lwq.in.deepwheel_excavator] at @s unless entity @e[type=marker,tag=lwq.site.deepwheel_excavator,distance=..44] run tag @s remove lwq.in.deepwheel_excavator
execute as @e[type=marker,tag=lwq.site.deepwheel_excavator] at @s as @a[distance=..32,tag=!lwq.in.deepwheel_excavator,gamemode=!spectator] at @s run function lwq:site/deepwheel_excavator/found
execute as @a[tag=lwq.in.emberwatch_outpost] at @s unless entity @e[type=marker,tag=lwq.site.emberwatch_outpost,distance=..68] run tag @s remove lwq.in.emberwatch_outpost
execute as @e[type=marker,tag=lwq.site.emberwatch_outpost] at @s as @a[distance=..56,tag=!lwq.in.emberwatch_outpost,gamemode=!spectator] at @s run function lwq:site/emberwatch_outpost/found
execute as @a[tag=lwq.in.emberwatch_siege] at @s unless entity @e[type=marker,tag=lwq.site.emberwatch_siege,distance=..76] run tag @s remove lwq.in.emberwatch_siege
execute as @e[type=marker,tag=lwq.site.emberwatch_siege] at @s as @a[distance=..64,tag=!lwq.in.emberwatch_siege,gamemode=!spectator] at @s run function lwq:site/emberwatch_siege/found
execute as @a[tag=lwq.in.frostwatch_observatory] at @s unless entity @e[type=marker,tag=lwq.site.frostwatch_observatory,distance=..48] run tag @s remove lwq.in.frostwatch_observatory
execute as @e[type=marker,tag=lwq.site.frostwatch_observatory] at @s as @a[distance=..36,tag=!lwq.in.frostwatch_observatory,gamemode=!spectator] at @s run function lwq:site/frostwatch_observatory/found
execute as @a[tag=lwq.in.greenwheel_farmstead] at @s unless entity @e[type=marker,tag=lwq.site.greenwheel_farmstead,distance=..56] run tag @s remove lwq.in.greenwheel_farmstead
execute as @e[type=marker,tag=lwq.site.greenwheel_farmstead] at @s as @a[distance=..44,tag=!lwq.in.greenwheel_farmstead,gamemode=!spectator] at @s run function lwq:site/greenwheel_farmstead/found
execute as @a[tag=lwq.in.ironspine_mine_gate] at @s unless entity @e[type=marker,tag=lwq.site.ironspine_mine_gate,distance=..68] run tag @s remove lwq.in.ironspine_mine_gate
execute as @e[type=marker,tag=lwq.site.ironspine_mine_gate] at @s as @a[distance=..56,tag=!lwq.in.ironspine_mine_gate,gamemode=!spectator] at @s run function lwq:site/ironspine_mine_gate/found
execute as @a[tag=lwq.in.lantern_archive] at @s unless entity @e[type=marker,tag=lwq.site.lantern_archive,distance=..44] run tag @s remove lwq.in.lantern_archive
execute as @e[type=marker,tag=lwq.site.lantern_archive] at @s as @a[distance=..32,tag=!lwq.in.lantern_archive,gamemode=!spectator] at @s run function lwq:site/lantern_archive/found
execute as @a[tag=lwq.in.lanternless_crossing] at @s unless entity @e[type=marker,tag=lwq.site.lanternless_crossing,distance=..64] run tag @s remove lwq.in.lanternless_crossing
execute as @e[type=marker,tag=lwq.site.lanternless_crossing] at @s as @a[distance=..52,tag=!lwq.in.lanternless_crossing,gamemode=!spectator] at @s run function lwq:site/lanternless_crossing/found
execute as @a[tag=lwq.in.rootwoven_shrine] at @s unless entity @e[type=marker,tag=lwq.site.rootwoven_shrine,distance=..52] run tag @s remove lwq.in.rootwoven_shrine
execute as @e[type=marker,tag=lwq.site.rootwoven_shrine] at @s as @a[distance=..40,tag=!lwq.in.rootwoven_shrine,gamemode=!spectator] at @s run function lwq:site/rootwoven_shrine/found
execute as @a[tag=lwq.in.saltwind_skyport] at @s unless entity @e[type=marker,tag=lwq.site.saltwind_skyport,distance=..84] run tag @s remove lwq.in.saltwind_skyport
execute as @e[type=marker,tag=lwq.site.saltwind_skyport] at @s as @a[distance=..72,tag=!lwq.in.saltwind_skyport,gamemode=!spectator] at @s run function lwq:site/saltwind_skyport/found
execute as @a[tag=lwq.in.skybreak_monastery] at @s unless entity @e[type=marker,tag=lwq.site.skybreak_monastery,distance=..76] run tag @s remove lwq.in.skybreak_monastery
execute as @e[type=marker,tag=lwq.site.skybreak_monastery] at @s as @a[distance=..64,tag=!lwq.in.skybreak_monastery,gamemode=!spectator] at @s run function lwq:site/skybreak_monastery/found
execute as @a[tag=lwq.in.sovereign_vault] at @s unless entity @e[type=marker,tag=lwq.site.sovereign_vault,distance=..76] run tag @s remove lwq.in.sovereign_vault
execute as @e[type=marker,tag=lwq.site.sovereign_vault] at @s as @a[distance=..64,tag=!lwq.in.sovereign_vault,gamemode=!spectator] at @s run function lwq:site/sovereign_vault/found
execute as @a[tag=lwq.in.stonebridge_exchange] at @s unless entity @e[type=marker,tag=lwq.site.stonebridge_exchange,distance=..56] run tag @s remove lwq.in.stonebridge_exchange
execute as @e[type=marker,tag=lwq.site.stonebridge_exchange] at @s as @a[distance=..44,tag=!lwq.in.stonebridge_exchange,gamemode=!spectator] at @s run function lwq:site/stonebridge_exchange/found
execute as @a[tag=lwq.in.war_room] at @s unless entity @e[type=marker,tag=lwq.site.war_room,distance=..28] run tag @s remove lwq.in.war_room
execute as @e[type=marker,tag=lwq.site.war_room] at @s as @a[distance=..16,tag=!lwq.in.war_room,gamemode=!spectator] at @s run function lwq:site/war_room/found
execute as @a[tag=lwq.in.wayfarer_hall] at @s unless entity @e[type=marker,tag=lwq.site.wayfarer_hall,distance=..52] run tag @s remove lwq.in.wayfarer_hall
execute as @e[type=marker,tag=lwq.site.wayfarer_hall] at @s as @a[distance=..40,tag=!lwq.in.wayfarer_hall,gamemode=!spectator] at @s run function lwq:site/wayfarer_hall/found
execute as @a[tag=lwq.in.wound_of_night] at @s unless entity @e[type=marker,tag=lwq.site.wound_of_night,distance=..52] run tag @s remove lwq.in.wound_of_night
execute as @e[type=marker,tag=lwq.site.wound_of_night] at @s as @a[distance=..40,tag=!lwq.in.wound_of_night,gamemode=!spectator] at @s run function lwq:site/wound_of_night/found
execute as @a[tag=lwq.in.wreck_of_starling] at @s unless entity @e[type=marker,tag=lwq.site.wreck_of_starling,distance=..52] run tag @s remove lwq.in.wreck_of_starling
execute as @e[type=marker,tag=lwq.site.wreck_of_starling] at @s as @a[distance=..40,tag=!lwq.in.wreck_of_starling,gamemode=!spectator] at @s run function lwq:site/wreck_of_starling/found
