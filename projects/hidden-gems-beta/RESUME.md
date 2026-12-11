# Resume — Hidden Gems mine on the BETA place

Place: universe 10783977372, place 102583151469622. Every pass prints `game.GameId` (must be
10783977372) and the Workspace BasePart count.

## Pass 41 state

| item | numbers |
| --- | --- |
| guard | gameId 10783977372, parts 19281, village parts outside our cavern and nodes 18500, seams 52 |
| tiers | timber 30 wide (z 900–960, y −34), dark 30 wide (z 1000–1060, y −76), vault 36 wide (z 1100–1180, y −118) |
| spur | x 4360 ± 44, z 866–1194, y 6 to −160 |
| seam retest | `Seam_vault_6`, 4 hits, `Spent=true`, cores 0 → 1, toast `Found a Tier 1 core (III)`; `Seam_vault_8` the same on the previous run |
| HUD counter | `NEXT: THE VAULT 1/12` — mined count and per-tier total read from `workspace.BETA_Nodes` |
| drift | still for 60 frames at (4360, −31, 930), (4352, −73, 1030), (4360, −114.4, 1146) |

## The drift, solved

`Promenade_Bedrock`, `PromenadeOuter_Bedrock` and the `Wellmouth cliff` parts are solid from
y 10 down to y −420 across z 862–1078, x 4320–4560. Tier 1 and tier 2 sit inside that mass, and
a character inside a solid part is pushed out of it — that push was the slide to the floor edge.

Fix: those parts go into the collision group `CavernSolid`, which does not collide with
`Default` (the player). 163 parts matched by name and position. Nothing in the village is moved,
deleted, resized or re-coloured; the surface the player walks on (`Promenade`, `MarketCourtFill`)
is not in that group.

The village ground ends in a `TownWall` (centre 4355,26,1094, 108 × 34 × 24) with no opening, so
the mine cannot be entered from ground south of z 1078. The mouth therefore stays at the cliff
face, 4360, −7, 872.

## Palette pass (this pass)

`applyPalette()` in `VillageCavern`: ClockTime 17.3, Brightness 1.5, ColourCorrection
saturation +0.15, contrast +0.2, Bloom 0.32 / threshold 1.35, Atmosphere density 0.38. Seams carry
a `Highlight` rim; the mouth carries a warm crest, two banners and a rim. The first attempt
(saturation +0.25, bloom 0.55, exposure +0.14) blew the vault out to near white; the vault seam
glow is now 2.2 instead of 4.0.

Not done: window glow on village houses (would mean adding parts to the village). The dusk warm
dots in the village wide shot are the village's own lamp posts.

## Open

- Tier 1 and tier 2 wide frames read teal and cramped: the camera sits inside the 30-wide room
  and the tier light is cyan. Needs a wider lens or a corner camera next pass.
- Pocket seams (19 of the 52) sit behind `PocketWall`, which nothing opens. They are marked with
  attribute `Pocket` and left out of the HUD total.
- The capture viewport is 2449 × 1106, so `720p readability` has not been tested at 720p.
- Mobile strip layout threshold changed to `width < 900 or portrait`, not played since.

## Next pass (owner's plan, not started)

The summon system: the Deep Well portal, one banner, one pull, one Miner girl, one Fighter girl.
Leave the village square ready.
