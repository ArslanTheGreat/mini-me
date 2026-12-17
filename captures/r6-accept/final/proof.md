# Round 6 acceptance close proof (final)

Reconstructed: 2026-12-17 00:37 UTC, during round 7, from the round 6 proof files already committed on origin (`captures/map-audit-r6-close/round-06/report.md`, `evidence.json`, `checks.log`, `SAVE-LOCK.md`). It is not a new PC-chat run and no owner PC frames were present in the workspace; no frames are claimed.

## Result
Round 6 of 20 on BETA place 102583151469622 saved once through `save_place` as **v757** (ACK: location TeamCreate, status Saved, version 757, message "Saved to Roblox."; live Studio started on v755; Team Create may have intermediate versions). Published stays **v681**; nothing published. Lock released.

## What passed (from committed round 6 evidence)
- Gate flowers: 4 White flower parts seated, bottom 8.60 = Timber box top 8.60.
- RusticShapes boot counter fixed and synced: fresh Play attrs HG_SpotCount=39, HG_TrunkCount=359, HG_CrownCount=39, HG_BareSpotCount=0, HG_DayCycle=true, HG_LightZone=true; live RusticShapes 16151 bytes (sha256 b54cd957120f854018f7196fc2627f0c3e7886eeac53bd63850bc6b8bdbc4741).
- HG_Clutter ground seating: live edit 18821 -> 20446 chars; rebuilt 137 parts; all remaining gap>1 parts are climb-only.
- Signs: 223 GUI/sign entries, 0 text faults; held light/sign/dressing counts (862 lights place-wide at round 6 audit).
- Town walks on saved v755: 7 passed (gate_planter 4.49, cutting_court_barrel1 8.34, cutting_house_front 3.18, barrel4 8.1, lanternpost3 8.02, clutter_lantern 7.87, gate_inside fell to y 3.03).

## Open items recorded in round 6
- Cave/deep walks failed (no ground streaming) and VillageCavern.start() boot was flaky; fixed in round 7 (saved v770).
- HG_VaultDress Ore sack x4 gap 1.15 off floor; fixed in round 7 (saved v770).
- Clutter climb clusters, Gloaming camp floats/DeepFlame, HG_Town_Dressing market cluster, RusticFinish stalls, Sleeper at (0,-1000000,0), DeepField ShaftLight B4/R120, Arena floor light B0.30/R34 (raised in round 7), 9 unanchored reward/cart lights, Chest_Cyclotron Handle B0/R0 remain open after round 6.

## Artifacts
- `captures/map-audit-r6-close/round-06/report.md`, `evidence.json`, `checks.log` (committed on origin).
- `captures/map-audit-r6-close/round-07/` (round 7 fix and walk proof).
- Owner PC frames are not in the workspace and are not claimed in this file.
