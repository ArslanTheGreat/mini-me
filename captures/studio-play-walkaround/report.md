# Studio Play map walk-around — 2026-12-18

- Place: `102583151469622` (open Roblox Studio BETA place, saved v828; published stays v681). No save, no publish.
- Studio: `C:\Users\tahas\AppData\Local\Roblox\Versions\version-9b2d1d8c74404035\RobloxStudioBeta.exe`, FileVersion/ProductVersion `0, 751, 0, 7511587`.
- Method: one real Studio Play session driven through Studio MCP (Client `Humanoid:MoveTo` walks, real `keyDown`/`keyUp` E presses, real mouse clicks at `AbsolutePosition + AbsoluteSize/2`). Far sites were teleported between (spawn → tree → trail → mine → ring gate → Deep Well → NPCs → Lost Meridian door); local routes were walked where the geometry allowed. No movement rounds, no source edits, no lighting edits.
- Frames are 1920x863 JPEG captures of a 2449x1101 viewport. Black character-loading frames were skipped.
- Audit docs read first on `main`: `docs/MAP-AUDIT-PASS33.md`, `docs/MAP-AUDIT-PASS34.md`, `docs/WORLD-AUDIT-PASS15.md` (all TEST ONLY, Play owed).

## Checklist result

| # | Item | Result | Frames |
|---|------|--------|--------|
| 1 | Spawn and mine-mouth sign | **Partial** — spawn OK; mine-mouth sign missing | `f01-spawn.jpg`, `f14-mine-mouth.jpg`, `f16-mine-mouth-landing.jpg` |
| 2 | Quest board + notice, left tracker after accept | **Partial** — tracker OK; board toast unchanged | `f02-quest-board-notice.jpg`, `f02b-quest-board-tap.jpg`, `f03-tracker-after-accept.jpg` |
| 3 | HUD at 320 px wide | **Partial** — layout numbers pass; no real 320 px viewport | (numbers only, see below) |
| 4 | Guidebook, bag, wallet open/close | **Pass** | `f04-bag-open.jpg`, `f04b-bag-closed.jpg`, `f05-guidebook-open.jpg`, `f05b-guidebook-closed.jpg` |
| 5 | Great Tree route and climb | **Fail** — route landing floats, climb unreachable from street | `f06-tree-base.jpg` … `f11-tree-lookout.jpg` |
| 6 | Ring gate and Deep Well arrival | **Pass** (Deep Well ring gate); **Fail** (Ring Gate of the Deep descend prompt) | `f25-deepwell-ring-approach.jpg`, `f26-deepwell-ring-gate.jpg`, `f27-deepwell-arrival.jpg`; `f22-ring-gate-approach.jpg`, `f23-ring-gate.jpg`, `f23b-ring-gate-close.jpg`, `f23c-ring-gate-north.jpg`, `f24-ring-gate-arrival.jpg` |
| 7 | Lost Meridian travel door and return | **Partial** — arrival OK; return blocked by save failure | `f36-lostmeridian-door-approach.jpg`, `f37-lostmeridian-door.jpg`, `f38-lostmeridian-arrival.jpg`, `f38b-lostmeridian-view.jpg`, `f39-lostmeridian-return-door.jpg`, `f39b-lostmeridian-returnpad.jpg`, `f40-return-to-town.jpg` |
| 8 | Grade III seam mining (1 hit/click, 3-swing, no trail) | **Pass with faults** — 3 E presses broke the seam one stage each; no trail seen in stills; card says Grade I; shards stayed 0 | `f17-dark-tier-arrival.jpg`, `f18-grade3-seam-dark1.jpg`, `f19-seam-hit1.jpg`, `f20-seam-hit2.jpg`, `f21-seam-hit3.jpg` |
| 9 | FallSave (no fall-through) | **Pass** on stair descent and dark-tier floor | `f15-mine-stair-dark-tier.jpg`, `f17-dark-tier-arrival.jpg` |
| 10 | Dim, hazy lighting, no blown-out whites | **Fail** | `f01`–`f05`, `f14`–`f21`, `f35` (luma below) |
| 11 | NPCs blocky R6 and talk when tapped | **Partial** — TownFolk talk works via E prompt, look blocky, rig is R15; HG_Cast talk does nothing; mouse tap does nothing | `f28`–`f35` |

## Details

### 1. Spawn and mine-mouth sign
- Spawn at `3995.7, 5.1, 816.3`, HP 100, R6 blocky player, `f01-spawn.jpg`. HUD: shards 0, NEXT TIMBER WORKINGS 0/11, quest panel "BREAK THE GLOWING ROCK / Swing the glowing rock three times. / 0 of 1 / +250 Shards", FIELD GUIDE, health 100, BAG/GEMS/PARTY(SOON)/RIDE/SHOP/SET, GUIDE.
- **Fault:** Mica Vale card overlaps the "FOLLOW THE BEAMS" board at spawn (`f01-spawn.jpg`).
- **Fault:** no ground mine-mouth sign. The only "MINE" text is the billboard on the high beam cap `VillageCavern.Wayfinding.Beam mine cap.BillboardGui` at `4360, 168.1, 872`. `MineMouth` at `4361.5, 8.7, 875` has posts, lintel, crest and banner cloth but no sign text. A search of all TextLabels for mine/shaft/trail/cavern found no ground sign. `f14-mine-mouth.jpg`, `f16-mine-mouth-landing.jpg`.

### 2. Quest board and tracker
- E on `Workspace.QuestBoardTap` ("Accept quest / Quest board", range 20, dist 7.3) fired `TRIGGER ... Accept quest by Mundane_Lion` (`f02b-quest-board-tap.jpg`), but the quest was already accepted at spawn (`Q_Accepted=true`, `Q_State=step`, `Q_Step=1`), so the toast did not change and the board did not show an accept step.
- Left tracker panel is visible and correct: `GuideHud` Title "BREAK THE GLOWING ROCK" @28,222, Line "Swing the glowing rock three times." @28,250, Progress "0 of 1" @28,276, "+250 Shards" @416,241 (`f03-tracker-after-accept.jpg`).
- **Fault:** RushHud line ("RUSH - THE VAULT - N s left - triple Shards", later "BASALT - N s left - triple Shards") at y≈302, 546x42 overlaps the FIELD GUIDE button @12,314 150x32 and the quest panel bottom. Seen in `f02-quest-board-notice.jpg`, `f29-npc-bram-near.jpg`, `f35-npc-pip-talk.jpg`.

### 3. HUD at 320 px
- Ran `.tools/luau.exe scripts/measure_hud.luau` in `mini-me`: `small phone 320x568 button 44.0 touch min 44.0 overlaps 0 middle 0.738 cards 3`; phone and tablet also 0 overlaps.
- Real 320 px device emulation was not reachable through Studio MCP (no device tool), so this is a layout-number pass only, not a visual 320 px capture.

### 4. Guidebook, bag, wallet
- Real click BAG centre (28,1015) opened `FieldBag` (BAG, Wallet "0 Shards • 0 Glimmer" @1224,38, tabs Deep Well/Gemkin/Equipment, Gear, Close @1230,987 121x44); click Close centre (1290,1009) closed it. `f04-bag-open.jpg`, `f04b-bag-closed.jpg`.
- Real click GUIDE centre (76,845) opened GUIDEBOOK (Title "GUIDEBOOK" @1068,338, "0 Shards - free page, tap a girl you hold for her card", FLOOR 0/1, FLOOR 2 LOCKED, Wren Stub/Mica Vale/June Moss/Bess Crag); click Close centre (1338,350) closed it (`guidebook=false`). `f05-guidebook-open.jpg`, `f05b-guidebook-closed.jpg`.

### 5. Great Tree route and climb
- **Fault:** the route landing step is at `HG_TreeRoute.Route landing step` `4104.0, 12.2, 786` while `StreetFloor` there is y=0.0. No stairs or ramp exist from the ground within x4080–4130, z770–805, y1.5–13 (only MapBoard at 4097,8,790.1, BoardPosts and the first 3 Route steps). Teleport to (4098,9,788) fell to y 3.0; walking to (4106/4124/4141/4160, 786) stayed at y≈3.0; MoveTo(4160,40.6,762) stalled at `4159.9, 3.2, 765.6`. The climb is not reachable from the street.
- `f06-tree-base.jpg` shows the camera inside a dark blob/black; `f09-tree-bough-landing.jpg` and `f11-tree-lookout.jpg` show walls/poles at ground level. `f07`, `f08`, `f10` are the same ground-level attempts.

### 6. Ring gate and Deep Well arrival
- **Pass:** `Workspace.DeepWellPortal.Portal step.Summon` ("Summon / DEEP WELL", range 14, dist 4.0) showed and fired with E (`TRIGGER ... Summon by Mundane_Lion`). `DeepWellGui` opened: DEEP WELL / SUMMON THE GIRLS OF THE WELL / COST 50 PER PULL / C 60% B 28% A 9% S 2.5% SS 0.5% / PITY 0/40 A+ 0/200 S+ / Collection: empty / PULL x1 / PULL x10 450 / COLLECTION. `f25-deepwell-ring-approach.jpg`, `f26-deepwell-ring-gate.jpg`, `f27-deepwell-arrival.jpg`. Closed with the CLOSE button (`f30c-deepwell-closed-npc-bram.jpg`).
- **Fault:** `HG_Town_G0.HG_Descent_Gates.PortalVeil_Top.DescendPrompt` ("Descend / Ring Gate of the Deep", range 14, hold 0.6 s, Enabled=true, RequiresLineOfSight=false) never showed and never fired. Tried from the south side at `4140.2, 3.0, 761.3` (dist 5.5) and the north side at `4140.0, 3.0, 758.5` (dist 5.7), with E held 1.3–1.5 s. No `PromptShown` or `PromptTriggered` event. `f22-ring-gate-approach.jpg`, `f23-ring-gate.jpg`, `f23b-ring-gate-close.jpg`, `f23c-ring-gate-north.jpg`, `f24-ring-gate-arrival.jpg` (same spot, no teleport).

### 7. Lost Meridian travel door and return
- **Pass (arrival):** E on `HG_TravelDoors.Door_LostMeridian.Rift.TravelPrompt` ("Travel / LOST MERIDIAN", range 12, dist 4.9) fired and moved the player to place `86033568702773` at `-0.0, 4.1, 2.0`. `f36-lostmeridian-door-approach.jpg`, `f37-lostmeridian-door.jpg`, `f38-lostmeridian-arrival.jpg`, `f38b-lostmeridian-view.jpg`. Lost Meridian shows the WELLMOUTH and LOST MERIDIAN door frames, Mica card, "No pickaxe equipped" toast, and HUD "NEXT: TIMBER WORKINGS" with no count and FINAL 0%.
- **Blocked (return):** at the return pad (`0, 0.6, 14`), E fired `TRIGGER Workspace.HG_TravelDoors.Door_Wellmouth.Rift Travel by Mundane_Lion`, but the player stayed in place. Server log: `[TravelDoors] save before travel for Mundane_Lion: ok=true saved=false` then `[TravelDoors] save failed for Mundane_Lion, travel paused in this server`. This is a local-Studio save/DataStore failure, not a missing prompt. `f39-lostmeridian-return-door.jpg`, `f39b-lostmeridian-returnpad.jpg`, `f40-return-to-town.jpg` (still in Lost Meridian).

### 8. Grade III seam mining
- Stairs walked from `4360, 3.5, 879` to `4360, -73, 1007.8` in ~7 s, HP 100 throughout, no fall-through. `f15-mine-stair-dark-tier.jpg`, `f17-dark-tier-arrival.jpg`.
- Seam `Workspace.BETA_Nodes.Seam_dark_1` at `4349.1, -71.1, 1010`: `Grade=3`, `GradeName=III`, `Hits=3`, `Pick=1`, `Spent=false`, prompt "Mine / Dark basalt seam" (hold 0, key E), billboard "III". Player stood at `4356.7, -73, 1009.7`.
- Three E presses each advanced one stage: after hit 1 `StageName=CRACKED, Stage=1, MineStr=1, DamageStage=1`; after hit 3 `Spent=true, StageName=BROKEN, Stage=3, MineStr=3, DamageStage=3, PaidDust=true`. Prompt changed "Mine" → "Mine 2" → broken. `f18-grade3-seam-dark1.jpg`, `f19-seam-hit1.jpg`, `f20-seam-hit2.jpg`, `f21-seam-hit3.jpg`.
- Player got `BETA_Cores=1`, toast "Found a Tier 1 core (I)", core card "Tier 1 core / Grade I of 5 · tier 1 of 5 / 1 in 2.0 cores / Cores 1". NEXT changed TIMBER WORKINGS 0/11 → DARK BASALT 0/10 → 1/10, FINAL 0% → 12%, C1 badge.
- **Fault:** a Grade III seam dropped a card and toast labelled Grade I / Tier 1.
- **Fault:** `BETA_Shards` stayed 0 despite `PaidDust=true`; server log `[Save] core cut for Mundane_Lion, saved now=false cores=1 shards=0 glimmer=0 lumen=0 pick=1`.
- **Fault:** HUD NEXT header still showed "TIMBER WORKINGS 0/11" after arriving in the dark tier until the seam broke.
- **Fault:** HUD NEXT header in Lost Meridian shows "TIMBER WORKINGS" with no count (`f38b`, `f39b`).
- No trail VFX is visible in the stills; motion could not be judged from stills.

### 9. FallSave
- No fall-through on the mine stair descent or the dark-tier floor (HP 100, y settled at -73). Teleports to the Great Tree landing and the ring gate fell to the street floor (y 3.0) as expected for a drop onto `StreetFloor`.

### 10. Lighting
- Daytime frames are over-bright with large blown-out white areas: `f01` mean luma 172.0, 29.5% of pixels ≥245; `f02` 169.8 / 28.5%; `f04` 178.3 / 31.5%; `f14-mine-mouth.jpg` 186.7 / **50.2%**; `f16` 176.3 / 17.9%.
- Dark tier is pale green-white, not dim or hazy: `f17` mean 193.4 / 3.8% ≥245; `f18` 201.1 / 23.0%; `f19` 200.5 / 22.9%; `f21` 202.8 / 26.7%.
- Night frames are darker (`f22` 133.7, `f23b` 142.6, `f29` 111.7, `f38` 73.3) but still have blown-out white signs (`f35-npc-pip-talk.jpg`: "The Cutting House" and "The Lantern..." signs).
- Lighting surface values during the session: clock 11.46 → 18.36, Brightness ~1.0–1.11, Ambient ~0.23, FogEnd 1200. No lighting was edited.

### 11. NPCs
- `Workspace.TownFolk.Person_*` (9 models: shopkeeper, queue_one/two, well_keeper, smith, walker_one/two, sweeper, sitter) are `RigType=R15` with 22–27 parts (UpperTorso/LowerTorso/LowerArm etc.), not R6. They look blocky in frame (`f35-npc-pip-talk.jpg`).
- **Pass (talk):** E on `TownFolk.Person_sweeper` "Talk / Pip" opened `HG_TalkScreen`: Who "PERSON SWEEPER", Line1 "Dust everywhere.", Line2 "It hides the shine in the seams.", CLOSE and "…". `f34-npc-pip-near.jpg`, `f35-npc-pip-talk.jpg`.
- **Fault:** the talk box header shows the raw model name "PERSON SWEEPER" instead of the display name "Pip" used by the prompt.
- **Fault:** a real mouse click on the NPC (Bram Oakes torso at screen 1223,531) did nothing; talk only opened with the E prompt. `f30-npc-bram-tap.jpg`.
- **Fault:** `HG_Town_G0.HG_Cast.Bram Oakes` (R6 parts: Head, Torso, ArmL, ArmR, LegL, LegR, Hat; no Humanoid) has a custom `TalkPrompt` ("Talk / Bram Oakes"). E fired `TRIGGER ... Talk by Mundane_Lion` twice, but `HG_TalkScreen` stayed empty and no talk box appeared. `f28-npc-bram-approach.jpg`, `f29-npc-bram-near.jpg`, `f30b-npc-bram-talk.jpg`, `f31-npc-bram-talk.jpg`.
- At `Person_shopkeeper` (Marlow) the nearest prompt was "Accept quest / Marlow" (QuestPrompt) and E accepted the quest instead of talking; the talk prompt on the same spot was not reachable. `f32-npc-marlow-near.jpg`, `f33-npc-marlow-talk.jpg`.

## Faults for the cloud lanes (no source fixes pushed from here)
1. Mine trail blocked in v828: `VillageCavern.Walkway rail` at `4355.3, 3.7, 865.5` (0.4x0.4x11.0, z860..871) plus walkway posts at z860/864/868, `Portal post` at `4353.4, 5.5, 872.0` and `Post brace` at `4351.8, 3.3, 870.4` stop the walk at `4354.0, 3.1, 866.1`. The pass 17 west-rail gap fix is absent in v828. `f12-trail-start.jpg`, `f13-trail-to-mine.jpg`, `f14-mine-mouth.jpg`.
2. Great Tree route landing step floats at y 12.2 over `StreetFloor` y 0.0 with no stairs or ramp; climb unreachable from the street. `f06`–`f11`.
3. `DescendPrompt` on `PortalVeil_Top` ("Ring Gate of the Deep") never shows or triggers from either side at ~5.6 studs (range 14). `f22`–`f24`.
4. RushHud line at y≈302 overlaps the FIELD GUIDE button and quest panel bottom. `f02`, `f29`, `f35`.
5. Lighting over-bright and blown out in daytime and mine/dark tier (up to 50% pixels ≥245); dark tier is pale green-white, not dim/hazy; night signs still blow out. `f01`–`f05`, `f14`–`f21`, `f35`.
6. TownFolk NPCs are R15 rigs, not blocky R6; talk header shows raw model name ("PERSON SWEEPER"); mouse tap does not open talk; `HG_Cast` Bram Oakes talk prompt fires but shows no talk box; shopkeeper quest prompt hides the talk prompt.
7. Grade III seam drops a Grade I / Tier 1 card and toast; `BETA_Shards` stays 0 after `PaidDust=true`.
8. HUD NEXT header stays "TIMBER WORKINGS 0/11" in the dark tier until a seam breaks; in Lost Meridian it shows "TIMBER WORKINGS" with no count.
9. No ground mine-mouth sign (only the high beam-cap "MINE" billboard).
10. Quest board accept toast does not change because the quest is already accepted at spawn.
11. Mica Vale card overlaps the "FOLLOW THE BEAMS" board at spawn.

## Environment limits
- Local Studio cannot save before travel in Lost Meridian (`saved=false`, "travel paused in this server"), so the return to town could not complete.
- No 320 px device emulation through Studio MCP; 320 px is layout numbers only.
- Trail VFX motion cannot be judged from stills.

## Not done
- No save, no publish, no source edits, no lighting edits, no movement rounds. `SAVE-LOCK.md`, Boofy's 13 read-only files and `Pickaxe.luau` were not touched.
