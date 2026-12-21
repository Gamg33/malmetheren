# Landmark builder

Code-defined landmark builds exported as vanilla 1.21.1 structure templates. See ADR 0004.

```
pip install pillow numpy
python3 tools/landmarks/build.py                       # all sites -> pack/datapacks/livingworld_landmarks
python3 tools/landmarks/build.py war_room --preview out # one site + PNG previews
python3 tools/landmarks/test_landmarks.py               # validation tests
```

In game (creative test world with the datapack): `/place template livingworld:<id> ~ ~-3 ~`.

- `lwbuild/structure.py` — voxel grid, block-state validation against the official 1.21.1 block report,
  fence/wall/stair connection resolution, NBT export.
- `lwbuild/shapes.py`, `lwbuild/kit.py` — roofs, timber framing, spires, stairs, windows, banners, cottages,
  fields, palisades, waterwheels.
- `lwbuild/render.py` — textured isometric preview with a depth buffer (approximate).
- `sites/<id>.py` — one script per landmark, with `META` and `build()`.
- `functions/` — hand-written functions copied into the datapack as `livingworld:<path>` (e.g. `livingworld:theater/place`).

Reference data and textures are downloaded on demand into `~/.cache/livingworld/mcmeta` (never committed).
Conventions: x east, y up, z south; fronts face south; `G` is ground level with a soil skirt below it.
