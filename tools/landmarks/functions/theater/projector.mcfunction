# Installs the WaterFrames projector in an already placed Starlight Cinema. Run it positioned at the
# template origin, e.g. /execute positioned <x> <y> <z> run function livingworld:theater/projector
# where <x> <y> <z> is the position the template was placed at. Needs the WaterFrames mod (docs/THEATER.md).
# The picture is 17 x 9 blocks, centred on the projector and thrown 25.9 blocks north onto the white screen;
# sound comes from the screen and carries 48 blocks. Players set the link in the projector's screen.
setblock ~12 ~8 ~27 waterframes:projector[facing=north,attached_face=up]{url:"",active:1b,min_x:-8.0f,max_x:9.0f,min_y:-4.0f,max_y:5.0f,projection_distance:25.9f,audio_offset:25.9f,render_distance:64,volume_min_range:10,volume_max_range:48,loop:0b,lit:1b,brightness:255,alpha:255,data_v:2s} replace
