# Living World server pack

Minecraft **1.21.1**, **NeoForge 21.1.268**, **Java 21**. The pack is a [packwiz](https://packwiz.infra.link/) pack in `pack/`.
Clients and the server read the same `pack/pack.toml` and download every mod straight from Modrinth (nothing is re-hosted).
Exact versions, hashes, licenses and boot results: [`docs/compatibility/PACK_VERSIONS.md`](compatibility/PACK_VERSIONS.md).

Pack URL (after the pack pull request is merged):
`https://raw.githubusercontent.com/Gamg33/malmetheren/main/pack/pack.toml`
Before merge, replace `main` with the branch name to test it.

## What is in it (layers)

| Layer | Purpose | Mods (plus their required libraries, added automatically) |
|---|---|---|
| 0 | Base | NeoForge, Living World mod (server only, `/livingworld version`, `/livingworld diagnostics`) |
| 1 | Industry and airships | Create, Create Aeronautics 1.3.3 (brings Sable), Create Ore Excavation |
| 2 | Combat and magic | Iron's Spells 'n Spellbooks, Better Combat, Create Big Cannons |
| 3 | Terrain and biomes | Terralith |
| 4 | Food and farming | Farmer's Delight, Serene Seasons |
| 4 | Look (players only) | Excalibur resource pack (16x medieval fantasy) |

CI (`.github/workflows/pack.yml`) boots a dedicated server with layers 0..0, 0..1, ... and restarts each once,
so a mod that breaks the server is caught in its own layer.

## Adding, removing or upgrading a mod

1. Add one line to `pack/mods.txt`, e.g. `5  jei  latest` (layer, Modrinth slug from the mod's URL, version).
   Resource packs work the same way (slug from `modrinth.com/resourcepack/<slug>`).
   Remove a mod by deleting its line. Pin a version by writing it instead of `latest`.
2. Push to a branch. The **Server pack** workflow pins the exact file, checks its hash, adds its required
   libraries, boots the server with it, and commits the pins back to the branch.
3. Merge. Players get the change the next time they start the game; the server the next time it restarts.

`latest` is resolved once and then frozen, so nothing ever upgrades by surprise. To move frozen entries to their
newest releases, run the workflow by hand (Actions > Server pack > Run workflow) with **upgrade** ticked, on a branch.
Configs go in `pack/config/` (synced to everyone) or `pack/defaultconfigs/` (server defaults for new worlds).
Only Modrinth mods are supported by the resolver; a CurseForge-only mod needs a hand-written `.pw.toml`.

**Never upgrade a mod on the live server without a backup** (`ops/backup.sh`) and a branch test: Create and
airship mods change block data between versions and worlds cannot always be downgraded.

## Server setup (Linux, macOS or WSL)

Needs Java 21 (Temurin), 8 GB RAM for the server process to start with, and port 25565 open.

```bash
git clone https://github.com/Gamg33/malmetheren.git && cd malmetheren
ops/pack/setup_server.sh ~/livingworld-server --livingworld-jar <path-to-livingworld-0.1.0.jar>
# read https://aka.ms/MinecraftEULA, then:
echo eula=true > ~/livingworld-server/eula.txt
~/livingworld-server/start.sh
```

- The Living World jar: download the `server-pack-logs` artifact of the latest **Server pack** run (it contains
  `lw/livingworld-0.1.0.jar`), or build it with `cd game && ./gradlew build` (`game/build/libs/`). It is server-only;
  players do not need it. You can leave `--livingworld-jar` out.
- `start.sh` syncs mods from the pack URL before every start, so a merged change reaches the server on restart.
- `server.properties` is written with **`allow-flight=true` (required: otherwise airship passengers are kicked for
  flying)** and the whitelist on. In the server console: `whitelist add <name>` for each friend, `op <your name>`.
- Backups: `ops/backup.sh ~/livingworld-server` while stopped (see `ops/README.md`).

**Windows host:** install NeoForge 21.1.268 with the official installer (*Install server*), put
`packwiz-installer-bootstrap.jar` (from its GitHub releases page) in the server folder, and start with a `start.bat`:
```bat
java -jar packwiz-installer-bootstrap.jar -g -s server https://raw.githubusercontent.com/Gamg33/malmetheren/main/pack/pack.toml
call run.bat --nogui
```
Add `allow-flight=true` to `server.properties` yourself.

### Hall of Beginnings demo on the modded server
Once the demo-map pull request is merged (it adds `pack/datapacks/livingworld_demo`), run the setup with `--demo`.
That makes a separate flat world `hall_demo` with the datapack; after the first start an op runs
`/function lwdemo:setup`. Set `level-name=world` in `server.properties` to switch back. The demo world is a
throwaway, not the campaign world.

## Client setup (each player)

Uses [Prism Launcher](https://prismlauncher.org/) (free, Windows/macOS/Linux), which runs packwiz on every launch.

1. Install Prism Launcher and sign in with your Microsoft account.
2. *Add Instance* > Vanilla **1.21.1**, then *Edit* > *Version* > *Install Loader* > **NeoForge 21.1.268**.
3. Download `packwiz-installer-bootstrap.jar` (packwiz-installer-bootstrap GitHub releases page) into the instance's
   `minecraft` folder (*Edit* > *Folder*; on some versions it is `.minecraft`).
4. *Edit* > *Settings* > *Custom commands*, tick it, and set **Pre-launch command** to
   `"$INST_JAVA" -jar packwiz-installer-bootstrap.jar https://raw.githubusercontent.com/Gamg33/malmetheren/main/pack/pack.toml`
5. *Settings* > *Java*: give it at least 6 GB of memory (Create + Terralith + Iron's).
6. Launch. The first launch shows a packwiz window downloading the mods; later launches only fetch changes.
7. *Multiplayer* > add the server address.

Client-only mods and resource packs install on players but not on the server, from the same list.

**Resource pack:** Excalibur is downloaded into `resourcepacks/` and switched on automatically for a new
instance (the pack ships an `options.txt` that is only written when the player has none). If you had already
launched the instance before, turn it on yourself: *Options* > *Resource Packs* > move **Excalibur** to the right.
It retextures vanilla blocks, items and mobs; Create, Iron's Spells and the other mods keep their own textures.
Some extras (random mob textures, connected glass) need OptiFine-style mods and are simply absent here.

## Known limits (see PACK_VERSIONS.md for the current run)
- CI proves the server starts, runs `/livingworld` commands, saves and restarts with each layer. It does **not**
  prove airships assemble and fly, cannons fire, or spells cast: those need people in game. Checklist:
  `tests/scenarios/P0-02-airship-baseline.md`.
- Create Big Cannons on a moving Sable ship is untested (master plan: test that combination separately).
- Serene Seasons changes when crops grow. If it is not fun, delete its line in `pack/mods.txt`.
- Iron's Spells is All Rights Reserved: fine to download from Modrinth, never re-host its jar.
