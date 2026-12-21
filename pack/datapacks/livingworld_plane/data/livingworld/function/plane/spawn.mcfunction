# Builds a small levitite plane just north of where this runs, 3 blocks up.
# Run as a player: /function livingworld:plane/spawn
# Needs Create, Simulated and Create Aeronautics (IDs checked against 1.3.3).
# Hull and wings: levitite keeps the craft afloat.
fill ~-1 ~3 ~-9 ~1 ~3 ~-2 aeronautics:levitite
fill ~-4 ~3 ~-6 ~4 ~3 ~-2 aeronautics:levitite
# Left rear propeller: motor -> clutch (lever on top) -> propeller. Starts switched off.
setblock ~-3 ~4 ~-3 create:creative_motor[facing=south]{ScrollValue:128}
setblock ~-3 ~4 ~-2 create:clutch[axis=z,powered=true]
setblock ~-3 ~4 ~-1 aeronautics:wooden_propeller[facing=south]
setblock ~-3 ~5 ~-2 lever[face=floor,facing=north,powered=true]
# Right rear propeller.
setblock ~3 ~4 ~-3 create:creative_motor[facing=south]{ScrollValue:128}
setblock ~3 ~4 ~-2 create:clutch[axis=z,powered=true]
setblock ~3 ~4 ~-1 aeronautics:wooden_propeller[facing=south]
setblock ~3 ~5 ~-2 lever[face=floor,facing=north,powered=true]
# Lift rotor mast: motor -> gearshift (lower lever: up/down) -> shaft -> clutch (top lever: on/off) -> propeller.
setblock ~ ~4 ~-7 create:creative_motor[facing=up]{ScrollValue:128}
setblock ~ ~5 ~-7 create:gearshift[axis=y]
setblock ~ ~6 ~-7 create:shaft[axis=y]
setblock ~ ~7 ~-7 create:clutch[axis=y,powered=true]
setblock ~ ~8 ~-7 aeronautics:wooden_propeller[facing=up]
setblock ~-1 ~5 ~-7 lever[face=wall,facing=west]
setblock ~1 ~7 ~-7 lever[face=wall,facing=east,powered=true]
# Pilot seat and the assembler.
setblock ~ ~4 ~-4 create:white_seat
setblock ~ ~4 ~-3 simulated:physics_assembler[face=floor,facing=north]
give @s simulated:honey_glue
give @s create:wrench
tellraw @s [{"text":"Plane built. ","color":"green"},{"text":"Honey-glue the whole plane (Ctrl+scroll to grow the box), then hold right-click on the Physics Assembler and pull its lever.","color":"gray"}]
