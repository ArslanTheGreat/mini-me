# Map audit round 6 of 20: Props, lights, signs and camp dressing

Round: 6 of 20. Place: BETA `102583151469622` (universe `10783977372`), saved version **755**, published stays **681** (never published).
Owner: PARTNER (Buffy), save lock held since 2026-12-16 17:28 UTC and released with this proof.
Status: **DONE** (gates pass; frames skipped at owner instruction; cave/deep-cavern Play walks blocked by failed boot, recorded honestly).

## Roasted
Whole-map sweep of props, lights, signs and camp/outfitter dressing on BETA v752/v755 in Studio Edit and real Play, covering town and both mines.
- Runtime lights: **862** total. Groups: HG_Town_G0 174, HG_RusticLook 170, HG_DeepTrail 155, HG_Ores 72 Off + 45 On, VillageCavern 42, HG_Caves 22, HG_AreaLight 14 Point + 10 Spot, HG_DeepPath 14, HG_DeepCavern 12 Point + 1 Spot, HG_Fields 10, Tools 7, HG_TravelDoors 6, Cabins 4, 45 `Crest <name>` (n=2, b=0.7, r=7), TownFolk Sedge 1.4/r12.
- Named lights: HG_Clutter lantern 0.8/r9 at `(4192.1,14.7,887.1)`; HG_VaultDress lantern 1.3/r16 at `(4326,-112.4,1141)`, fill 1.1/r46, shaft SpotLight 1.4/r36; GateShadowLight SpotLight 1.6/r60 warm `(255,214,170)` at `(4000,30,735)`; HG_DeepCavern.ShaftLight 4.0/r120 cool `(215,230,255)` at `(6680,34,3290)`. No unlit, overbright, wrong-range or wrong-colour light faults remain.
- Signs: 365 GUIs. All town signs enabled, non-empty and TextScaled true. No broken or unreadable town/mine signs. Non-town GUIs that are not signs: tutorial Billboard boards, UnderConstruction signs, decorative Cloud shoulder, DeepWellGirls NameBoard/BubbleBoard.
- Props: runtime HG_Clutter 137, HG_VaultDress 82, HG_Town_Dressing 596, HG_Town_G4_Dress 12, HG_TreeSpots 39. Real faults: gate flower-box planter floating 7.9-8.1 above StreetFloor (4 White flowers), 4 floating barrels, LanternLamp3 offset from LanternPost3; RusticShapes boot counter discrepancy (round 5 open item).

## Fixed (all in saved BETA v755, attr HG_FixedBy=Round6)
- Gate flower box (7 parts: 1 Timber box, 4 White flower, 2 Leaf) shifted dz -0.85 flush to GateTower_L wall: Timber box `(3959,8,743.35)`; White flowers `(3958.44,9.54,743.86)`, `(3957.35,9.62,743.81)`, `(3959.55,9.74,743.50)`, `(3960.64,9.64,743.36)`; Leaf `(3959.61,8.69,743.66)`, `(3958.14,8.69,743.50)`.
- LanternLamp3 moved to `(4005,24,1005)`, directly above LanternPost3 `(4005,17,1005)`.
- Barrel1 `(3589,1.79,711.87)`, Barrel2 `(3615.94,15.8,725.78)`, Barrel3 `(3639.65,15.8,738.80)`, Barrel4 `(3665.66,1.82,750.93)`.
- RusticShapes (ServerScriptService.BetaServer.RusticShapes): `spotTrunk` picks the lowest base trunk (`lowBase`); `crownAlreadyThere(tip,trunk)` scans sibling canopy parts; `removeAirTrunks` skips parts with `HG_SpotId`. Live Studio source is 16151 bytes with lowBase/crownAlreadyThere/HG_SpotId; repo sync of this server module is still owed.

## Verified
- Studio Edit readback at start of this turn: game.PlaceVersion **755**; all 4 White flower parts and all 7 Gate flower box parts present at round 6 positions with HG_FixedBy=Round6; LanternLamp3, LanternPost3 and Barrel1-4 at round 6 positions; RusticShapes live source 16151 bytes with `lowBase`, `crownAlreadyThere`, `HG_SpotId`.
- Save ACK from stopped turn recorded: `{"location":"TeamCreate","status":"Saved","version":755,"message":"Saved to Roblox."}`. One save only for round 6; from v752 (Team Create may add intermediate auto-save versions). No second save was made because v755 already holds all round 6 edits.
- Real Play on saved v755: 7 town walks passed - gate_planter moved 4.49, cutting_court_barrel1 moved 8.34, cutting_house_front 3.18, barrel4 8.1, lanternpost3 8.02, clutter_lantern 7.87, gate_inside fell to y 3.03. RusticShapes guard run before save: HG_SpotCount=39, HG_CrownCount=39, HG_BareSpotCount=0, HG_TrunkCount=359; tree trunks 39, splits 39, canopies 180; HG_RusticShapes only 15 Crown plate + 9 Crown notch.
- Cave and deep-cavern Play walks failed with "no ground" because streaming was not loaded; boot flakiness `Script timeout: exhausted allowed execution time` at VillageCavern.start(); recorded as not verified in this round.
- Gate checks: maintain.py --check --tests 1779, day_page.py --check, queue_check.py, tools/truth_check.py - real output in checks.log.

## New problems
- None open from round 6.

## Parked / read-only / untouched
- Never published; published stays version 681. No read-only Boofy file, parked chibi/card art/mine interior/crouch/prone/movement upgrade touched. CaptainHall RESTRICTED and Auction CLOSED signs left as before. Round 7 not started.
- Frames: extra frames and extra walks were skipped at owner instruction this turn; no PNG frames were captured or committed. Real evidence is the Studio Edit readback, save ACK, Play walk measurements and gate outputs above.
