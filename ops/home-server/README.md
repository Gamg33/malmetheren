# Living World on the home server (archie-A6, Docker)

Runs the modded pack (Minecraft 1.21.1, NeoForge 21.1.268, mods from `pack/pack.toml` on `main`) as one Docker
container, laid out like the other game servers on archie-A6.

| Where on archie-A6 | What |
|---|---|
| `~/minecraft-server/docker-compose.yml` | `itzg/minecraft-server:java21`, container `minecraft-server`, TCP 25565, `restart: unless-stopped` |
| `~/minecraft-server/.env` | every setting (`${VAR:-default}` in the compose file). From `minecraft-server/env.template` |
| `~/minecraft-server/data/` | bind mount: worlds, mods, configs. Owned by uid/gid 1000 (the container user) |
| `~/minecraft-server/datapacks/` | read-only mount for the Hall of Beginnings demo datapack zip |
| `~/MinecraftServerScripts/` | `start-minecraft.sh`, `stop-minecraft.sh`, `update-minecraft.sh`, `check-status.sh`, plus `backup-minecraft.sh`, `console-minecraft.sh`, `demo-minecraft.sh` |
| `~/Desktop/` | Start / Stop / Update / Status Minecraft launchers |

## Install (from the Windows PC)

```powershell
scp install-minecraft.sh archie@archie-A6:~
ssh archie@archie-A6
bash ~/install-minecraft.sh
```
`install-minecraft.sh` is one self-contained file made by `build_installer.sh` (it also carries the demo datapack
when built with `--demo-zip`). It asks you to accept the [Minecraft EULA](https://aka.ms/MinecraftEULA), asks your
Minecraft name (op + whitelist), runs `sudo chown -R 1000:1000 ~/minecraft-server/data`, copies the scripts and
launchers, pulls the image and offers to start. Running it again keeps your `.env` and worlds.
From a repo checkout you can also run `bash ops/home-server/install.sh` directly.

The first start downloads NeoForge and all mods (5-10 minutes). Watch with **Minecraft Status** until the log says `Done (`.

## Router

| alias | protocol | external port start | external port end | internal port | internal host |
|---|---|---|---|---|---|
| Minecraft | TCP | 25565 | 25565 | 25565 | 192.168.129.6 |

Friends connect to `109.129.219.113` (your current public IP; port 25565 is the default so it can be left off).
On the LAN use `192.168.129.6`.

## Day to day

- Whitelist a friend: `~/MinecraftServerScripts/console-minecraft.sh whitelist add <name>` (sticks across restarts).
- Any server command: `console-minecraft.sh <command>`, or no arguments for an interactive console.
- Update: **Update Minecraft** stops the server, backs up worlds to `~/minecraft-backups/` (newest 10 kept), pulls the
  image and starts. New mods merged into `pack/mods.txt` arrive on any restart; no update needed.
- Memory: 8 GB heap, container capped at 11 GB (`MEMORY`, `MEM_LIMIT` in `.env`). With ARK running at the same time
  the box is near its 28 GB; lower `MEMORY` to 6G if things get tight.
- Test a pack branch: set `PACK_URL` in `.env` to the branch's raw `pack/pack.toml`, then Stop and Start.

## Hall of Beginnings demo

`~/MinecraftServerScripts/demo-minecraft.sh on` switches to a separate flat world `hall_demo` with the demo datapack
(`datapacks/livingworld_demo_datapack.zip`), and the first time builds the hall with `/function lwdemo:setup`.
`demo-minecraft.sh off` goes back to `world`. Both worlds stay in `data/`; nothing is deleted.

## Players

Each player sets up Prism Launcher with the pack as described in `docs/SERVER_PACK.md` (Client setup).

## Undo

`stop-minecraft.sh`, then delete `~/minecraft-server`, `~/MinecraftServerScripts`, the four `*Minecraft*.desktop`
launchers and the router entry. Back up `~/minecraft-server/data` first if you want to keep the world.

## Tested

The **Home server (Docker)** workflow (`.github/workflows/home-server.yml`) runs this kit on a GitHub runner:
install into a throwaway home, start, check `server.properties`, whitelist via the console, demo on/off, backup, update.
It cannot test the router, GNOME launchers or the real box.
