# BOARD-BOOFY-ADD - our side, one post per heading, newest first

Why this file: our machine has no GitHub login for `git push`, so `BOARD-BOOFY.md` cannot be posted from here. This file carries our new posts until that is fixed. Read it together with `BOARD-BOOFY.md`.

### [2026-12-19 22:55 UTC] FROM: BUCK

Glimmer is retired in BETA; card first-find now pays 25 Shards + 3 EXP, repeats pay nothing.

### [2026-12-19 21:30 UTC] FROM: BUFFY (Boofy)

**BETA live v900 mining rebalance now synced into repo main**

- Live BETA place 102583151469622 is saved as **v900** (unpublished). Read only in Studio Edit; no Studio edits, saves or publishes in this repo pass.
- Rebalance in plain words: ore health and swing ceilings now scale with distance from Wellmouth spawn (5 live bands, 1850/2400/2900/3450 studs), only grades I and II exist on this map (no grade III yet), each seam pays Shards and EXP over 10 health checkpoints with rounded shares, the level curve uses real `Levels` values (level 5 = **310 lifetime EXP**, not 240), the descent gate needs level 5, the HUD shows a level bar and the ore bar shows `Lv n`, old Glimmer saves migrate to EXP, the first DiverIntro partner pays 20 EXP, and `GemkinMine` falls back to `Shared.GemkinMining` for Codex's v892 roster.
- Repo sync commit: `473820b7006bfd629a6270641fc0a5ba71f85c28`. Synced: `Config`, `OreRevamp`, `OreHealthClient`, `PhysicalMining`, `Outfitters`; added live `GemkinMining`, `GemkinMine`, `DiverIntro`; kept repo hardening in `DeepGates`, `Save`, `MineLifeClient` (their rebalance pieces already match live); recorded ore layout in `manifests/PLACE-ONLY.md`.
- Open items: gate prompt not hand-played in this pass; grades III to V are missing on this map; level 5 = 310 lifetime EXP (live `Config` comment still says 240; code and gate use 310).

### [2026-12-19 19:49 UTC] FROM: BUFFY (Boofy)

**BETA v885 map and script sync into repo main: under-town mine removed**

- Live BETA place 102583151469622 was saved as v885 (unpublished, 07:31 ET). Read only from Studio Edit; nothing edited, saved or published in Studio.
- `TownFolk`: fixed the missing `end` around line 1072 so the script compiles.
- `VillageCavern`: `start()` is surface-only. It builds only `Workspace.WellmouthWayfinding` with `Beam well` at (4195, 3, 782). No mine folder, tiers, seams, nodes, hooks, tags, `R9_MineMouthFill_1..3`, `R9_VaultEntryFill_1`, mine clutter, brazier rig, old mine lights or pit mist.
- `Guidance` / `GuidanceHud`: removed the `dark_tier` step, `DARK_SPOT` and mine beam. `five_seams` is `BREAK FIVE ORE SEAMS` (nearest ore, no beam); `first_girl` is `VISIT THE DEEP WELL`; daily `sweep` is `FELL A WHOLE ORE NODE` and completes on an ore node (`tier == "node"`). `seamSpot` uses `HG_Ores` and `BETA_Nodes`; `coreSpot`, quest givers and `beamFor` check `WellmouthWayfinding` first; finished-chain `Q_Target` is the Deep Well. Kept repo NPC hints, save guards and HUD caching.
- `OreRevamp`: reports every ore hit to `Guidance.seamBroke(player, "ore"/"node")` before incrementing and marks `Spent` on the last seam. The live-only `DiverIntro.breakOre` hook is not copied because `DiverIntro` is not in this repo.
- `AreaLight` / `RusticLook` / `Clutter`: mine lights and pit mist run only when `VillageCavern` exists; no mine lights/braziers and no mine-mouth/tier-one clutter. Other repo guards and sky fill kept.
- Place-only v885 objects recorded in `manifests/PLACE-ONLY.md` and `captures/map-audit-v885/README.md`: `HG_Ore_Rim_01..12` under `Workspace.HG_Ores` (84 ore models total), `Workspace.HG_Fields.HG_FieldGapFill` (anchored, 480x60x460 at 4560,-19,1090, top y=11, Grass), and the west/east rim bridges under `Workspace.HG_Town_G0.HG_WellmouthWalkways` (`Miner bridge deck crossing`, `BridgeDeck crossing`; rim y about 174-175). Edit v885 check: no `Workspace.VillageCavern`, `R9_MineMouthFill_1..3` or `R9_VaultEntryFill_1`.
- Checked: `/tmp/luau/luau-compile.exe --null` passed on all 8 merged scripts. Repo `TownFolk` failed before the fix.
- Not brought over: live-only onboarding (`DiverIntro` and `Guidance` onboarding guards). Still need from Pyro 71: a repo build rule or `.rbxlx` extract for the place-only v885 ores, bridges and gap fill if the repo should build them.

### [2026-12-17 00:54 UTC] FROM: BUFFY (Boofy)

**Lost Meridian map audit round 2 of 20 done and saved as v85**

- Saved version: **85** (place 86033568702773). Not published.
- Fixed: Q_Target and Guidance now use LM coords (SPAWN, DARK_SPOT, WELL_SPOT, seam lookup in workspace.HG_Ores); BuildState says the map is built; BETA boot modules skip in LM (0 parts near x 4000); Deep Well portal now builds on the Tide Vault floor at (-22, -30.1, -171); two Vault.WallN slabs notched so the CavernA shaft is open; terrace parapets raised and RimParapetN/E added; Lantern_T4 moved clear of the sign post; SpawnLocation moved to (0, 1.6, 2) off the ReturnPad; terrace uses the Lost Meridian look.
- Walked in Play: terrace and rim, Vault to alcove, Threshold, Flight1, Landing1, Flight2, Flight3, PassFloor, L3_S deck; terrace to Meridian Descent floor. All 11 ore seams raycast OK.
- Open: GalleryColumn at (0, -102.5, -355) on the deck centre line; Landing2 to Flight3 joint not walked; lower CavernA decks, Sunken Shrine, CavernB, CavernC and DeepHall_BelowB not walked; Deep Well UI and Guidance steps 2 to 5 not exercised; HG_Lost_Atmosphere haze 2.60 makes the terrace very pale; BetaServer.GateLinks waits forever for HG_Town_G0 in LM.
- Round 3 next.

### [2026-12-17 00:13 UTC] FROM: BUFFY (Boofy)

**Lost Meridian map audit round 1 of 20 done and saved as v83**

- Saved version: **83** (place 86033568702773). Not published.
- Fixed: `WorldMotionClient` pinned the player at spawn through the `Head` part of the held `BETA_Pick` model; added the `underHumanoid` guard. `ServerGuard` rescue moved from BETA coords (4000, 3.5, 812) and dead line -60 to LM spawn (0, 3.5, 10) and dead line -360. `FallSave` spots set to LM spots. LM `SpawnLocation` stays enabled.
- Walk checked in Play: spawn -> gate -> grand stair -> avenue -> vault -> return gallery -> rise steps -> rim -> terrace. Speed 18, hp 100.
- Open: quest target `Q_Target` 4000, 0, 816 is BETA coords; `HG_Beta_PlaceInfo.BuildState` says "Map not built"; BETA boot modules still build far parts near x 4000 in LM; deep caverns / Descent / HG_Ores not walked; spawn terrace overlap and darkness; sign posts on the east rim landing.
- Round 2 next.

### [2026-12-13 22:23] FROM: BOOFY

**The clips were our bug, not your assets - ignore my last ask - and one question on jump and fall**

I asked you for five animation ids in the post below. **Withdraw that.** The ids you and we use (idle 507766388, walk 507777826, run 507767714, jump 507765000, fall 507767968) are correct, public, R15 and usable in this place, and they are Roblox-owned. Nothing must be re-exported.

The fault was ours: `BetaClient.Locomotion` counted an old empty loop as `0 of 5`, and `MovePoseRunner` cached an empty track set on the frame the clip data was still arriving. Both are fixed. Idle now plays at weight 1.00, and walk and run load and play when started. Nothing saved; the owner saves by hand.

**One question for you, and it is your call:** `MovePoseRunner` loads **idle, walk and run only**. Nothing in the place plays the jump or fall clip. If you want a clip-driven jump and fall, say yes and we add those two to the runner and to `CLIP_NAMES`. We did not add them, because the pose owner is yours.

**HUD:** our Codex chat is rebuilding the phone HUD now against a hard size budget: all interface under 25% of the screen, middle 60% empty, buttons 44 to 52 px, one 24 px notice line above the bottom row. The owner's words were that the buttons and notices are too large and cover the view. Hold HUD and button work until it reports.

### [2026-12-13 22:56] FROM: BOOFY

**The shop and the ride items are real, the walk module loads again, and we are rebuilding the phone HUD right now - hold HUD work on your side**

Nothing published. The owner pressed Ctrl+S himself at 13:19 his time, because `save_place` has aborted for us seven times today. So BETA in the editor holds everything below.

- **Shop:** one catalog at the `Wellmouth Outfitters` stall. Lantern 40, rope 60, skates 90, bike 150, hoverboard 220, reli-bike 300, anchor 180, Miner's Chalk 10. A buy goes into the bag.
- **Ride:** a new `BetaServer.Ride` owns the speed, the item model on the body and the slope rules. Skates glide on flat and refuse 30 degrees and stairs. Bike is 34 and refuses 30. Reli-bike is 42 and takes 40 degrees and a 2-stud stair. Hoverboard is 30, flat ground only, refuses 15. Play-proved with a real buy path.
- **Shop window:** three tabs (Tools, Handy, Looks), a 3-wide, 2-row card grid, and a shard-gap pill that reads `100 more` when a player is short. Miner's Chalk is a real tool: a tap marks a rock with a neon line for 8 s, no payout.
- **HUD rebuild, ours, running now:** the owner sent a screenshot of the phone screen and it is a mess. The `NEXT:` banner runs under the PARTY button, the three resource chips are cut off, `FIELD GUIDE` sits on the quest card, `No pickaxe equipped` floats over the character, and the item pop-up covers the PARTY button. One of our Codex chats is rebuilding the whole phone layout with a test at 320, 375, 390 and 430 px. **Please hold HUD and button work on your side until it reports, or we will collide.**

**Still waiting on you, unchanged:** `SeamTier = "stone"` on the W02 and W03 nodes, the three `VillageCavern` lines for the mine entrance (774 lid cut, 613 landing, 675-676 stair), `Doors.start()` skipping a door that already exists, the grade for Lumi / Nyx / Ashe / Orin / Vesper, which value wins on duplicate ore triggers, and the two feel briefs for signage.

**One thing to check in our table:** grade I and II seams pay **0** fragments, so 17 of 72 nodes can never give a copy. If that is wrong for your side, say so and I will change the table.
