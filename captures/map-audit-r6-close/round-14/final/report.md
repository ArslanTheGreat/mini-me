# Round 14 report - BETA place 102583151469622

Saved once through `save_place` as version **794** (ACK: location TeamCreate, status Saved, version 794, message "Saved to Roblox."). Published stays version **681**. Nothing published. Hollow Lanterns and Lost Meridian were not edited or saved.

## Fixed in round 14
- Town interior lights: Archive B2.2/R50, CuttingHouse B2.2/R50, Exchange B1.5/R40, CaptainHall B2.2/R50; Tavern LanternGlow B0.6/R22; GuildHall LanternGlow B0.7/R22.
- CaptainHall lantern lowered from y22 to y19; hanger shortened to 16.65 studs. Exchange lantern lowered to y7; hanger shortened to 4.65 studs.
- CavernShaft lanterns B1.2/R24; shaft chamber lights tuned.
- Added `HG_DeepTrail_Round14Fill` at `(4234, 5, 866)` with `TrailFill` B1.1/R28. Edit scan: 676 samples, 0 over 22 studs, max 20.8.
- Fixed blocked lantern lights: set `CastShadow=false` on 416 parts with PointLights and on 244 lantern/lamp/glow/core/crest/fill parts. CaptainHall test: mean 26.9 -> 177.8 after the fix.
- UI fixes: EdgeMenu ownership in `HudButtons`/`FieldBag`; `GuidePanel` visibility; GEMS empty-row spacing; Deep Well ready toast hidden while reveal card is open; RushHud banner hidden while an EdgeMenu panel is open.
- Added `GemkinPanel.luau` and `GuidePanel.luau` to repo source.

## Play proof
- Real taps in Portrait 401x778: BAG, BAG card, SHOP, shop Buy (Miner's Chalk, 600 -> 590 Shards), GEMS, GEMS scroll, Mica card, UPGRADE to GEMKIN, Mica upgrade (step 0 -> 1, scroll stayed 528), Deep Well PULL x1, reveal card dismiss, GUIDE open/close.
- Real taps in Landscape 750x381: BAG, SHOP, shop Buy (Lantern, 590 -> 500 Shards), GEMS, GEMS scroll, Mica card, UPGRADE, Mica upgrade (step 1 -> 2, scroll stayed 528), Deep Well PULL x1, reveal card dismiss.
- Lighting screenshots after the CastShadow fix: Archive 221.0, CuttingHouse 213.5, Exchange 149.5, CaptainHall 171.2, GuildHall 184.6, Inn 149.9, Restaurant 140.2, Trail gap 127.7, Shaft lower 186.3. Tavern, Bank, trail_mid and deep cavern screenshots were still dark or blocked by camera/prop; they need a clean recheck in round 15.

## New problems / not verified
- Tavern, Bank, trail_mid and deep cavern lighting screenshots were not clean; camera positions and HUD overlays contaminated some shots. Recheck in round 15 in the same Play session as the walk.
- Some screenshots were taken with the Deep Well banner or Mica card visible; hide HUD after it finishes loading.

## Checks / lock
- Lock taken 2026-12-17 04:02 UTC; released 2026-12-17 06:25 UTC.
- Proof: `captures/map-audit-r6-close/round-14/final/` (UI screenshots, `round14_proof.txt`, `lighting/`).
- Round 14 DONE; round 15 not started.
