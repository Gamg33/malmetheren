# Scenario: place landmark templates (manual, pending)

Status: **pending** — not run. Needs a Minecraft 1.21.1 client (vanilla or the NeoForge pack).

1. Build: `python3 tools/landmarks/build.py` (or download the `landmark-datapack` CI artifact).
2. Make a disposable creative superflat world. Copy `pack/datapacks/livingworld_landmarks` into
   `<world>/datapacks/`, then `/reload` and check `/datapack list` shows it enabled.
3. For each id, stand on clear ground and run `/place template livingworld:<id> ~ ~-3 ~`
   (templates have a 3-block soil skirt below ground level). Large sites need the area loaded:
   `/forceload add ~ ~ ~180 ~160` first if parts are missing (20 Citadel of Dawn is 180 x 160).
   Sites 19, 20, 23 and 24 do not clear terrain: flatten or use superflat first. Place 14 Skybreak Monastery
   high in the air.
4. Check and screenshot: front (south) view, back view, interior of every building.
5. Record: missing/odd blocks, banner patterns and sign texts present, War Room armour stands wearing armour,
   doors/beds intact, fences/walls/stairs connected, water behaviour at the farmstead mill race, lighting
   (no mob spawns inside), performance when placing.
6. Expected known limits: vanilla blocks only, no loot tables, no mobs, Create machines absent.
