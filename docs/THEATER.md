# Starlight Cinema (watch YouTube together)

A picture house for the starter area where players watch YouTube videos together on a big in-game screen,
like the Garry's Mod theaters. The screen is a projector from the **WATERFrAMES** mod. Playback is synced
from the server, so everyone in the room sees the same moment of the video.

## Mods (on top of All the Mods 10: Aeronautics)

| Mod | CurseForge | Version | Side | Why |
|---|---|---|---|---|
| WATERFrAMES: Multimedia Displays | `waterframes` | 2.1.23 (NeoForge 1.21.1) | server + client | Projector, TV and frame blocks that play video and image links. 2.1.23 adds Sable (Create Aeronautics) support, so screens also work on airships. |
| CreativeCore | `creativecore` | 2.13.59 | server + client | WATERFrAMES' GUI and network library |
| WATERMeDIA: Multimedia API | `watermedia` | 3.0.4 | client (optional on the server) | Video decoding and YouTube link handling |
| WATERMeDIA: Binaries | `watermedia-binaries` (check the exact name in the app) | newest | client only | Bundles FFmpeg, which decodes the video on the player's PC |

The server gets the first three from `extras/cf-mods.txt`, which `ops/atm10a/install-atm10a.sh` writes
(itzg `CURSEFORGE_FILES`). Edit the list in the installer, not on the server, because the installer rewrites it.

Why WATERFrAMES: it is the most used NeoForge 1.21.1 mod that plays YouTube links on in-game screens
(230k+ downloads of the 1.21.1 NeoForge builds on Modrinth), it supports Sable, and it syncs playback through the
server. Alternatives seen and not chosen: Vista (TVs and cameras, no YouTube in its notes), WebDisplays fork
(a full web browser in the world, heavier and not synced), and several small "cinema" mods with few downloads.
WATERFrAMES 3.0.0-alpha.2 exists but is an alpha, so the stable 2.1.23 is pinned.

Licenses: WATERFrAMES is All Rights Reserved with permission to use it in modpacks from CurseForge or Modrinth.
WATERMeDIA uses a non-commercial license, which is fine for a private friends' server. We download the files
from CurseForge and do not re-host them.

## Players: one-time setup (CurseForge app)

1. In the CurseForge app, open your **All the Mods 10: Aeronautics** profile and click **Add More Content**.
2. Search for these and install them: **WATERFrAMES**, **CreativeCore**, **WATERMeDIA: Multimedia API** and
   **WATERMeDIA: Binaries**. Pick the NeoForge 1.21.1 files whose versions match the table above.
   **Pick the versions by hand.** The app installs the newest WATERFrAMES (3.0.0-alpha), which cannot talk to
   the server's 2.1.23. The error is "waterframes:active channel missing on the server side". To fix it, open the
   ⋮ menu on the WATERFrAMES row, choose Change version, and pick `NEOFORGE-mc1.21.1-v2.1.23`. Also install
   CreativeCore `CreativeCore_NEOFORGE_v2.13.59_mc1.21.1.jar`, which the alpha does not pull in.
3. Start the game and join as usual. If a mod is missing or the versions differ, the server tells you which one
   when you connect.

Windows on ARM and Android launchers are not supported by WATERMeDIA.

## Using the cinema

- Walk up the centre aisle to the projection gallery above the lobby. The projector is the block in the middle of
  the gallery railing, facing the screen.
- Right-click the projector, paste a YouTube link (for example `https://www.youtube.com/watch?v=...`), and save.
  The picture appears on the white screen at the front, 17 x 9 blocks. The sound comes from the screen and
  carries about 48 blocks.
- Anyone can use it in survival (WATERFrAMES defaults). Pause, seek and volume are in the same screen.
- If the picture is not lined up with the white screen, change Width, Height, Position or Projection distance
  in the projector's screen. The preset numbers are calculated from the WATERFrAMES source code, but nobody
  has checked them in game yet.

## Ops: placing it

The template is `livingworld:starlight_cinema` in the `livingworld_landmarks` datapack (25 wide, 36 deep, 30 high,
entrance facing south).

- Easiest: stand where the north-west corner should go, on the ground, and run `/function livingworld:theater/place`.
  It places the building one block lower, so its floor replaces the ground, and installs the projector.
- If the building was placed with `/place template livingworld:starlight_cinema <x> <y> <z>`, install the
  projector with `/execute positioned <x> <y> <z> run function livingworld:theater/projector`.
- The projector is a modded block, so it is not inside the vanilla template. Without WATERFrAMES installed, the
  function fails and the building stays a vanilla shell with a white screen.

## Tests

- `python3 tools/landmarks/test_landmarks.py` checks the template blocks against vanilla 1.21.1, and
  `CinemaTests` checks that the projector command matches the template: position, projection distance, and a
  picture that exactly covers the white screen.
- CI workflow **Theater (ATM10A + WaterFrames)** (`.github/workflows/theater.yml`) runs the real installer,
  boots ATM10A with the extra mods, places the cinema, checks the screen, seats, marquee and the projector's
  stored data, restarts the server, and checks them again (`.github/scripts/check_cinema.sh`).
- Not tested: video playback itself. That needs a real client with a display and sound. Manual check:
  two players install the client mods, join, set a YouTube link, and confirm both see the same moment, that
  the picture fits the screen, and that the sound fades outside the building.

## Rollback

Remove the three lines from the `cf-mods.txt` block in `ops/atm10a/install-atm10a.sh`, re-run the installer,
and restart the server. itzg removes the mods it added. Placed projectors become air, and the building stays.
