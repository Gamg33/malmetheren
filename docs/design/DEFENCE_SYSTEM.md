# Siege defences: tower-defence design (P2-03)

Status: **design only, nothing built**. Owner direction (2026-12-18): the siege defences should play like a tower
defence / Dungeon Defenders hybrid: placeable towers, upgrades, a builder role, lanes, and a build phase between
waves, while players fight alongside their towers. This page extends master plan section 7 "Tower defence and
gunner stations". It does not replace the P0-05 build/buy evaluation: any third-party turret or cannon mod
must still prove ownership, ammo and targeting through an adapter before it replaces an original tower.

## Core loop

1. **Between sieges (days):** the town researches tower types, crafts tower kits and stocks the supply depot.
   Players mark **build pads** and **lanes** in the claim.
2. **Preparation (2 min) and intermissions (90 s):** the **build phase**. Placing, upgrading, selling and repairing
   towers is only allowed on pads, and only in these phases or outside a siege. The HUD shows the next wave's
   lane forecast (from the watchtower) so players can react.
3. **Active wave:** towers fire automatically. Players fight, crew towers for stronger shots, and the builder repairs
   and reloads. Placing new towers is locked, but repairs and reloads are allowed.
4. **After the siege:** damaged towers become repair jobs (from the existing `RepairReport`). Nothing is
   destroyed: a tower at 0 HP is *disabled* until repaired.

## Build pads and lanes

- **Lanes** are waypoint paths the town draws from each spawn anchor (outside the claim) to a gate or the core. The
  siege adapter only routes enemies along registered lanes, so tower placement matters and pathing is predictable.
  Lane validation at registration: walkable, length bounds, at least one lane per spawn anchor, no lane through
  another town's claim.
- **Build pads** are a placeable block inside the claim. Each pad has a size class (small / large) and a facing.
  Towers can only be placed on pads, which gives: no tower spam, a known entity/block-entity budget, and
  validation done once at placement instead of every tick.
- **Defence budget** per town tier caps total pad slots: e.g. tier 1: 4, tier 2: 6, tier 3: 9, tier 4: 12,
  tier 5: 16 (tune in data).

## Tower roster (MVP 5, then 2 more)

| Tower | Role | Pad | Targets (priority) | Notes |
|---|---|---|---|---|
| Ballista | single target, long range | small | armoured > commander > nearest | the MVP manual + auto tower |
| Repeater | fast fodder clear | small | nearest scout/infantry | low damage per shot, high rate |
| Arcane obelisk | slow + area pulse | small | clustered groups | slows; no damage to shields first |
| Flak lantern | anti-air | small | flyers only | the only cheap answer to `ash_wing` |
| Ward pylon | aura | large | none | shields the core and nearby nodes; disrupters target it |
| Heavy cannon | breach elites | large | breacher > commander | needs crew or a Create-fed loader to fire at full rate (later, P0-05) |
| Watchtower | intel | large | none | reveals the next wave's lanes and makeup; extends tower range slightly |

Every tower is a data definition (`data/livingworld/livingworld_defence/towers/*.json`): id, pad size, cost,
range, arc, rate, damage per tier, target priority list, ammo type and draw, upgrade path, HP.

## Upgrades

- 3 tiers per tower, paid in town stockpile materials plus a tier-specific component (e.g. brass parts from
  engineering, ember shards from sieges). Each tier gives a clear jump: tier 2 more damage/range; tier 3 a
  **specialisation** (one of two), e.g. ballista → *piercing bolt* or *chain harpoon*.
- Sell/refund: 75% of the materials outside a siege, 50% during build phases. Every refund goes through the ledger,
  with no duplication if a tower is broken and sold in the same tick.
- Research unlocks tower types per town tier (tier 1: ballista + repeater; tier 2: obelisk + flak; tier 3: pylon +
  watchtower; tier 4: heavy cannon).

## Builder role

The **engineer profession** (master plan section 5) is the builder role, not a class. Anyone can place tier 1 towers.
Engineer ranks unlock:

- faster placement and upgrades during the short build phase;
- **field repair** of disabled towers during a wave (channelled, interruptible);
- **reload** from the depot when towers run dry;
- one personal "trap" placement per wave (e.g. tar pit or caltrops on a lane), Dungeon Defenders style.

Class synergy: rangers and artillery-minded classes get crewing bonuses, healers can repair ward pylons, fighters
hold chokepoints. These are bonuses, never requirements.

## Crewing (manual mode)

A player can mount a ballista or cannon. Manual fire is stronger (accuracy, a charged special shot) but still uses
server-validated aim. The server checks seat ownership, firing arc, range, cooldown and ammo, and only ever takes
the aim direction from the client. Damage is always worked out on the server.

## Ammo and the supply depot

Towers draw ammo/energy from a linked depot within range. Players deposit items into the depot; later, Create
belts and mechanical loaders can feed it (adapter after P0-02/P0-05). There is no infinite unattended ammo, and a
dry tower stops firing and flags itself on the HUD.

## Safety rules (server-validated)

- Towers belong to the settlement. They only fire during an active wave, only at that siege's tagged enemies, and
  only inside the town's claim plus its lanes.
- No friendly fire, no damage to players or other towns, no block damage.
- Fire is scheduled by a per-town tower tick (e.g. every 4 ticks), not per entity. Target search is limited to
  the siege's enemy list (at most 25 alive).
- Rate limits on manual fire packets. The client never reports hits or damage.

## How it connects to the existing siege core

- `SettlementSnapshot.objectiveNodes` already carries TOWER/WARD nodes with virtual HP. Each placed tower registers
  one, so archers, disrupters and flyers already know how to attack them.
- Build-phase gating uses `SiegeState.PREPARATION` / `INTERMISSION`.
- Enemy roles already map to tower answers: flyer → flak, breacher → cannon/ballista, shieldbearer → obelisk,
  scout swarm → repeater.

## Proposed tickets

1. **P2-03a Tower core (pure logic):** tower/pad/lane data and validation, targeting priority, fire scheduling,
   ammo draw, upgrades and refunds, with tests in the same style as the siege core.
2. **P2-03b First two towers in-world:** build pad block, ballista (auto + crewed) and repeater, depot block.
3. **P2-03c Remaining towers and engineer abilities:** obelisk, flak, pylon, watchtower, traps, repair/reload.
4. **P2-03d Create / third-party adapter:** heavy cannon via Create Big Cannons or a custom fallback, belt-fed depot.

Open owner choices: pad counts per tier, whether selling is allowed mid-siege, and whether traps are an engineer
perk or a town upgrade.
