# BETA map audit round 19 of 20 (place 102583151469622)

## Saved version
- Reloaded saved **v867** first (BETA studio id 134f9a4c-39ff-40b2-803d-3907e6863b38; Edit readback lights 493, enabled 492, shadows 2, sources 208, Bank/Tavern fills present) and worked on BETA only.
- Saved through `save_place` with notes `"Round 19 map audit"` twice:
  1. **v871** (early save, first edits in): `{"message":"Saved to Roblox.","notesSaved":true,"location":"TeamCreate","status":"Saved","version":871}` (from saved v867; Team Create may add intermediate versions). It held the Gemkin card-art fix and the first HUD lift.
  2. **v872** (final save): fresh Play verify of v871 showed the first HUD lift put the health bar on the companion portrait card; corrected the placement and saved again: `{"message":"Saved to Roblox.","notesSaved":true,"location":"TeamCreate","status":"Saved","version":872}`. Final saved version is **v872**.
- Final Edit readback after Play stopped (`_hg_tmp/r19/final_edit_v872.log`): PlaceId 102583151469622, Edit PlaceVersion 818 (stale Studio readback), lights **493** (enabled **492**), shadows **2**, Lua sources **208**, baseParts 25718; HudButtons 29696 chars (gemkinPicture=1, pictureUses=2); MineLifeClient 41864 chars (gapX=1, yOffset=1); BankBackFill en=true B=0.45 R=24 at (4358.4,20.0,946.0); TavernPorchFill en=true B=1.10 R=30 at (3387.0,18.5,839.0); old TravelDoorsClient gone, maintained BetaClient.TravelDoorsClient present.
- Published stays **v681**; nothing published. Hollow Lanterns (107283362385679), Lost Meridian (86033568702773), SAVE-LOCK.md and the shadow policy were not touched.

## 1) Fresh Play pass (reloaded v867, real keys and taps)
- Boot: clean boot after silent 28 s wait; bootlog ends `guidebook ready > party > party ready`; viewport 991x452; spawn (3995.44,5.03,817.03), HP 100, pick attr 1, Wood Pickaxe in hand, shards 0, toast "Mica joined you - the guidebook is in the HUD".
- Movement: real W/A/S/D via user_keyboard_input; first W moved 3995.4,817.0 -> 3995.46,814.0; walked on foot to StarterRock and VillageOutcrop_1.
- Starter pick / tutorial seam: real left clicks at viewport center with Wood Pickaxe; prompt Mine/Seam enabled; StarterRock broke (3/3), shards **0 -> 255**, glimmer **0 -> 20**, HUD NEXT: TIMBER WORKINGS 1/11, toast 255 SHARDS.
- First seams at reachable tier gates:
  - Timber (Grade I, Pick 1): VillageOutcrop_1 3 real clicks -> BROKEN, Spent=true, "Found a Tier 2 core (I)"; Seam_timber_3 at (4349.1,-29.1,921.4) 3 real clicks -> BROKEN, Spent=true, shards **255 -> 510**, "Found a Tier 4 core (I)".
  - Dark basalt (Grade III, Pick 2): Seam_dark_1 at (4349.1,-71.1,1010) 3 real clicks refused, no state change, toast "This seam needs a Stone Pickaxe."
  - The Vault (Grade V, Pick 3): Seam_vault_1 at (4346.1,-113.1,1110) 3 real clicks refused, no state change, toast "This seam needs a Gold Pickaxe."
- Outfitters stall (FAULT, open): no world Wellmouth Outfitters model/prompt; `Outfitters.Market.stall()` has no caller and `Config.outfitters.position=(4344,0,856)` is inside Verdant Pass bell tower. Shop UI works via BAG tap -> Gear: OUTFITTERS lists Miner's Chalk 10 Shards, Lantern 40, Rope 60, Stone Pickaxe 250 Shards + 20 Glimmer (wallet 510 / 20).
- Bank (FAULT, open): `Deposit / Bank counter` prompt present/enabled on BankCounter (4361.2,13.5,941); real E gave no UI/toast/attribute change; no handler in sources.
- Tavern (FAULT, open): `Order / Tavern bar` prompt present/enabled on TavernBar (3387.5,13.5,843); real E gave no effect; same unwired prompt pattern.
- GEMS panel / Gemkin card: real tap GEMS opened GEMS (Shards 510, FRAGMENTS empty, FULL GEMS tap one, Mica Vale 1 copies - level 0, CLOSE); real tap Gem_mica opened GEMKIN profile (Mica Vale, Grade A, tier 1, family Verdant, copies 1, level 0 of 4). Function PASS; card row and profile banner were blank -> **fixed** (see below).
- Mine mouth: Workspace.VillageCavern.MineMouth (4360,0,872-875), Mine sign (4360,7.1,869.8), Mouth lamp (4360,8.3,875.5), portal posts/lintel, Landing (4360,-0.3,875.5); fresh look shot shows MINE sign readable and clean portal.
- Stale tutorial quest card (FAULT, open): after rock broke, GuideHud still showed BREAK THE GLOWING ROCK / Swing the glowing rock three times. / 1 of 1 / +250 Shards; real reward taps at (491,262) did nothing.

## 2) Fixes saved (v871 / v872)
1. **Blank Gemkin art fixed** (HudButtons, v871): cardFace IDs are Decal assets and do not draw in ImageLabel. Added `gemkinPicture(id, art)` using existing Shared.CardArtIds image assets; maps miner/mica -> mica (90345925998487), fighter/pip -> pip (70724442186023); row/profile prefer picture with old fallback. Fresh v872 Play: row Art loaded=true 36x36, profile banner Art loaded=true 268x128, both image `rbxassetid://90345925998487`; real taps opened/closed panels.
2. **Desktop HUD overlap fixed** (MineLifeClient, final v872): HealthBar no longer sits under QuestPanel at 991x452. `liftHealthBar` checks QuestPanel intersection and lifts the bar above it, right of GuideButton; phone widths keep the default bottom-left layout. Fresh v872 Play: desktop QuestPanel [12,214 566x96], HealthBar [170,160 250x42], no visible element overlap (v871 first try at 586,260 overlapped companion card and was corrected before final save); phone 319x547: QuestPanel [12,193 217x114], HealthBar [16,344 250x42], BottomRow [66,392 142x93], no overlap.

## 3) Look pass and phone-size HUD
- One fresh shot per main zone on v872 at noon, HUD/character hidden, 10 s settle: spawn plaza 162.2 / 2.2% dark / 16.7% bright; bank interior 73.9 / 22.8% / 0.0% (dark brick wall surfaces; r18 fill unchanged and r18 fixed upward view still 141.7 / 0.5% / 0.0%); tavern 180.2 / 0.0% / 0.1%; mine mouth 180.6 / 1.0% / 13.5%; timber 163.3 / 0.1% / 0.0%; dark basalt 154.1 / 4.4% / 2.4%; vault 68.6 / 43.8% / 1.3%; deep cavern 103.5 / 13.3% / 0.0%; extra market 96.4 / 15.6% / 0.2%.
- No wrong-facing or floating sign/prop, no text overlap and no new dark spot beyond zone design found. Vault shot has dark ceiling/right edge beyond the lit seam floor; left untouched (keep current look/brightness; lighting trade is Pyro 71's call).
- Phone-size HUD (device 568x320 portrait -> viewport 319x547, v872): clean; all HUD text inside screen; two-row bottom bar sits below HealthBar with no overlap (geometry above). Desktop HUD after fix also clean.
- No lighting, material, colour, geometry or shadow-policy edit; lights 493 (492 on), shadows 2 unchanged.

## 4) Notes / open items for round 20
- Open faults reported above: missing Outfitters world stall; dead Bank and Tavern prompts; stale tutorial quest card after the rock breaks.
- Vault dark ceiling/edges noted, no light change.
- Look-shot limits: market/timber/deep angles close to walls/stalls; vault dark pixels mostly unlit ceiling/right edge.
- No FPS tuning done this round. Fresh Play needed a clean-boot retry helper (Boot:74 timeout occasional); MCP disconnects handled with fresh connections.
- Shots local only: `_hg_tmp/r19/shots/` (play01/05/06/08/09/10/15/16/46/49/52, look shots, verify_r19*). Proof on origin: `captures/map-audit-r6-close/round-19/` (`report.md`, `faults.txt`, `look.txt`).
- Nothing published; SAVE-LOCK.md untouched; round 20 not started.
