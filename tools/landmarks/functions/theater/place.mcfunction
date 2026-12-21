# Places the Starlight Cinema with its north-west corner at your feet (it is 25 wide, 36 deep, faces south)
# and installs the WaterFrames projector. Run as an op: /function livingworld:theater/place
place template livingworld:starlight_cinema ~ ~-1 ~
execute positioned ~ ~-1 ~ run function livingworld:theater/projector
