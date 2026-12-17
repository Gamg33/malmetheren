# ADR 0004: Landmarks start as code-generated vanilla structure templates

- Status: accepted (first passes; owner review pending)
- Date: 2026-12-17

## Context
The owner supplied a 24-landmark concept atlas (AI-generated images with suggested footprints). We need a
repeatable way to turn concepts into placeable builds without live-world editing, and the cloud build host
cannot run a Minecraft client to look at the results.

## Decision
- Each landmark is a Python script in `tools/landmarks/sites/` that writes a vanilla structure template
  (`DataVersion` 3955, Minecraft 1.21.1). Every block id and property is validated against the official
  1.21.1 block report (mirrored by misode/mcmeta) at build time; unknown blocks fail the build.
- Templates go into the datapack `pack/datapacks/livingworld_landmarks` (pack_format 48) as
  `livingworld:<id>`. The `.nbt` files are generated binaries: they are gitignored, rebuilt by CI and uploaded
  as a workflow artifact.
- Vanilla blocks only for now. Create machinery (harvester, drills, cranes) is left as marked bays or vanilla
  stand-ins, because the plan wants players to build working machines and Create jars are not wired in yet.
- A textured isometric preview renderer (`lwbuild/render.py`) gives a visual check against the concept art.
  It is an approximation; in-game review is still required.
- When a landmark gets a manual detail pass in creative, export it with a structure block / `/place` workflow,
  store the edited `.nbt` under `worlds/templates/landmarks/` with a note on its generator version, and from
  then on treat that file (not the script) as the source.
- Templates are not registered in worldgen. Placement is manual (`/place template`) on a staging copy until
  P0-04 (seed and terrain lock) and the landmark register define real locations.

## Consequences
- Builds are reproducible, reviewable in diffs and cheap to iterate from screenshots.
- Detail level is a first pass (shape, palette, rooms, props), below a hand-built showpiece.
- Block entities with data (banner patterns, signs, armour-stand equipment) use the 1.21.1 formats as we
  understand them; verify in game (see tests/scenarios/LANDMARKS-placement.md).

## Addendum (atlas 05-24)
- Small and medium sites write explicit air above ground level inside their volume, so `/place` clears
  terrain and trees. Very large or open sites (19, 20, 23, 24) and the floating 14 do not, to keep the
  templates small; they expect flattened or open ground.
- Mod-only effects are drawn with vanilla stand-ins that cannot trigger behaviour: rift and portal
  surfaces are stained glass (never nether portal blocks), cannons are blackstone and grindstone props,
  automatic tower sites are capped with dispensers that hold nothing, and airships are decorative.
