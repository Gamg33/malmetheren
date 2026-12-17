# P0-02 airship baseline (two clients)

Setup: staging dedicated server with only NeoForge 21.1.268, Create, Sable, Aeronautics (exact files from mods.lock.json) and `livingworld`. Two clients with the same files. Back up with `ops/backup.sh` first.

| # | Scenario | Pass criteria | Result |
|---|---|---|---|
| 1 | Both clients join | No mismatch errors; `/livingworld diagnostics` all OK | pending |
| 2 | Player A assembles a small balloon ship near spawn | Assembly succeeds, both clients see it | pending |
| 3 | Both players board, A flies 300+ blocks crossing several chunk borders | No desync, no player falls through, server TPS stays ~20 (`/livingworld diagnostics`) | pending |
| 4 | Put a chest with known contents on the ship; fly; inspect | Contents unchanged, no duplication | pending |
| 5 | B dismounts mid-flight, then disconnects and reconnects | B reappears safely; ship intact | pending |
| 6 | Dock / land at a second location | Ship stable after landing | pending |
| 7 | Fly ship out of view distance of all players, then return | Ship unloaded and reloaded intact at same place | pending |
| 8 | Stop server cleanly with ship in air and on ground, restart | Ship and cargo present after restart | pending |
| 9 | `ops/backup.sh`, then `ops/restore.sh` into fresh dir, boot it | Ship, cargo, player inventories match pre-backup | pending |
