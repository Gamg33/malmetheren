# Server pack versions (generated)

Generated 2026-12-19 by `ops/pack/inspect_jars.py`. Minecraft 1.21.1, NeoForge 21.1.268, Java 21.
Edit `pack/mods.txt`, not this file. Boot column = a dedicated server with layers 0..N started and stopped cleanly in CI.

| Layer | Mod | Version | Side | Mod ids in jar | License | Added because | Boot |
|---|---|---|---|---|---|---|---|
| 1 | [Create](https://modrinth.com/mod/create) | 6.0.10+mc1.21.1 | both | create | LicenseRef-Create-Mod-License | listed | pass |
| 1 | [Create Aeronautics](https://modrinth.com/mod/create-aeronautics) | 1.3.3+mc1.21.1 | both | aeronautics_bundled | LicenseRef-Simulated-Project-License | listed | pass |
| 1 | [Create Ore Excavation](https://modrinth.com/mod/create-ore-excavation) | 1.21.1-1.6.8 | both | createoreexcavation | MIT | listed | pass |
| 1 | [Sable](https://modrinth.com/mod/sable) | 2.0.6+mc1.21.1 | both | sable | LicenseRef-PolyForm-Shield-License-1.0.0 | needed by create-aeronautics | pass |
| 2 | [Better Combat](https://modrinth.com/mod/better-combat) | 2.4.0+1.21.1-neoforge | both | bettercombat | LicenseRef-All-Rights-Reserved | listed | pass |
| 2 | [Create Big Cannons](https://modrinth.com/mod/create-big-cannons) | 5.11.7 | both | createbigcannons | LicenseRef-Create-Big-Cannons-License | listed | pass |
| 2 | [Iron's Spells 'n Spellbooks](https://modrinth.com/mod/irons-spells-n-spellbooks) | 1.21.1-3.16.5 | both | irons_spellbooks | LicenseRef-All-Rights-Reserved | listed | pass |
| 2 | [Cloth Config API](https://modrinth.com/mod/cloth-config) | 15.0.166+neoforge | both | cloth_config | LGPL-3.0-only | needed by better-combat | pass |
| 2 | [Curios API](https://modrinth.com/mod/curios) | 9.6.1+1.21.1 | both | curios | LGPL-3.0-or-later | needed by irons-spells-n-spellbooks | pass |
| 2 | [Geckolib](https://modrinth.com/mod/geckolib) | 4.9.6 | both | geckolib | MIT | needed by irons-spells-n-spellbooks | pass |
| 2 | [Iron's Lib](https://modrinth.com/mod/irons-lib) | 1.21.1-2.5.0 | both | irons_lib | LicenseRef-All-Rights-Reserved | needed by irons-spells-n-spellbooks | pass |
| 2 | [playerAnimator](https://modrinth.com/mod/playeranimator) | 2.0.4+1.21.1-forge | both | playeranimator | MIT | needed by irons-spells-n-spellbooks | pass |
| 2 | [Ritchie's Projectile Library](https://modrinth.com/mod/rpl) | 2.1.2 | both | ritchiesprojectilelib | MIT | needed by create-big-cannons | pass |
| 3 | [Terralith](https://modrinth.com/mod/terralith) | 2.6.2 | both | terralith | LicenseRef-Stardust-Labs-License | listed | pass |
| 3 | [Lithostitched](https://modrinth.com/mod/lithostitched) | 1.8.1-neoforge-21.1 | server | lithostitched | MIT | needed by terralith | pass |
| 4 | [Farmer's Delight](https://modrinth.com/mod/farmers-delight) | 1.21.1-1.3.4 | both | farmersdelight | MIT | listed | pass |
| 4 | [Serene Seasons](https://modrinth.com/mod/serene-seasons) | 10.1.0.9 | both | sereneseasons | LicenseRef-All-Rights-Reserved | listed | pass |
| 4 | [GlitchCore](https://modrinth.com/mod/glitchcore) | 2.1.0.2 | both | glitchcore | LicenseRef-All-Rights-Reserved | needed by serene-seasons | pass |

## Boot results

| Layers | Result | Mods loaded | Time to Done | Notes |
|---|---|---|---|---|
| 0..0 | pass | 1 | 24s / 18s |  |
| 0..1 | pass | 5 | 34s / 27s |  |
| 0..2 | pass | 14 | 36s / 30s |  |
| 0..3 | pass | 16 | 42s / 30s |  |
| 0..4 | pass | 19 | 43s / 30s |  |

## Required mod ids not shipped as their own jar

- create needs mod id 'flywheel' [1.0.0,2.0) (side CLIENT); not a separate jar in the pack (may be bundled: com.tterrag.registrate:Registrate MC1.21-1.3.0+67, dev.engine-room.flywheel:flywheel-neoforge-1.21.1 1.0.6, net.createmod.ponder:ponder-neoforge 1.0.82+mc1.21.1)
- create needs mod id 'ponder' [1.0.82,) (side BOTH); not a separate jar in the pack (may be bundled: com.tterrag.registrate:Registrate MC1.21-1.3.0+67, dev.engine-room.flywheel:flywheel-neoforge-1.21.1 1.0.6, net.createmod.ponder:ponder-neoforge 1.0.82+mc1.21.1)
- lithostitched needs mod id 'apollib' [1.2.0,) (side BOTH); not a separate jar in the pack (may be bundled: maven.modrinth:apollib 1.2.0-neoforge-21.1)
