# WORLD-AUDIT-PASS9 - world / walk-around lane, Pass 9

Pass 9 of the world / walk-around lane, starting from current main (`247e576e`, after pass 8 close-out). All passes stay TEST ONLY; the Studio Play checklist stays owed on TahaLaptop.

- **Proof level:** TEST ONLY. **0 Studio Play frames** in this pass. No save, no publish.
  `SAVE-LOCK.md` untouched. Boofy's 13 read-only files and other lanes' files untouched.
- **Baseline:** v794, R6 only, joint C0 only, never `Right Shoulder.Transform`, no R15.
- **Method:** 20 fresh rounds in scope: HUD, buttons, solid collision, too-bright white lights (spawn and seams), prompts, travel doors, FallSave, settings/bag, guide/cards, talk/photo mode, seam floor and rush. Each round writes a failing test first, makes a real fix, runs the focused test to green, syncs the map copy byte-identical, records the round here, adds a `docs/PROOF-LEDGER.md` row, records proof under `captures/world-audit-pass9/round-NN/`, posts a `FROM: BUCK` `claim holds;` heading, and pushes to `main`.
- **New in pass 9 vs passes 1 to 8:** every round names a fresh fault and source line not fixed by passes 1 to 8. Some restore guards that were lost in the v794 restore; those guards are newly tested and fixed in files and fields passes 1 to 8 did not touch.

## Round 1 - QualityClient declares panelWidth before placePanel

- **Fault / gap:** QualityClient declared `local function panelWidth` after `placePanel`, so `placePanel` read a nil global when the settings row resized on boot and on camera swaps.
- **Fix:** Moved `panelWidth` above `placePanel` so the local is in scope before `placePanel` reads it, in BETA and the map copy.
- **Test:** `scripts/test/test_world_pass9_round01.py` failed first (1 failure), then passed (OK).
- **New vs passes 1-8:** New: QualityClient settings-row scope fault; pass 8 round 3 fixed ROW/paintRow order, not panelWidth.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 2 - ToolInput cooldownOf rejects non-finite Cooldown

- **Fault / gap:** `cooldownOf` accepted a NaN or infinite `Cooldown` attribute: NaN let every tap through and infinity blocked the tool forever.
- **Fix:** Rejected NaN and infinite Cooldown values with the 0.4 s fallback, in BETA and the map copy.
- **Test:** `scripts/test/test_world_pass9_round02.py` failed first (1 failure), then passed (OK).
- **New vs passes 1-8:** New: ToolInput tool cooldown finite guard; pass 8 never touched cooldownOf.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 3 - Ultimate.canFire rejects non-finite charge and clock values

- **Fault / gap:** `Ultimate.canFire` passed a NaN charge as full and NaN/infinite clocks into the cooldown check, and an infinite readyAt reached `%d` formatting.
- **Fix:** Added finite charge, readyAt and now guards returning still charging or cooling down before the format, in BETA and the map copy.
- **Test:** `scripts/test/test_world_pass9_round03.py` failed first (1 failure), then passed (OK).
- **New vs passes 1-8:** New: pass 9 round 3 fault in `Ultimate.luau` not covered by passes 1 to 8.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 4 - VillageSnipeHud RenderStepped rejects a non-BasePart root

- **Fault / gap:** The HUD loop read `root.Position` after finding any child named HumanoidRootPart or a PrimaryPart, so a malformed character errored every frame.
- **Fix:** Nilled a non-BasePart root before the camera check and before `root.Position`, in BETA and the map copy.
- **Test:** `scripts/test/test_world_pass9_round04.py` failed first (1 failure), then passed (OK).
- **New vs passes 1-8:** New: pass 9 round 4 fault in `VillageSnipeHud.luau` not covered by passes 1 to 8.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 5 - HudClient read and compact reject non-finite currency values

- **Fault / gap:** HudClient read returned a NaN or infinite attribute straight to compact, which printed nan or inf in the chip text.
- **Fix:** read now accepts only finite numbers and compact falls back to 0 on a non-finite value, in BETA and the map copy.
- **Test:** `scripts/test/test_world_pass9_round05.py` failed first (1 failure), then passed (OK).
- **New vs passes 1-8:** New: pass 9 round 5 fault in `HudClient.luau` not covered by passes 1 to 8.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 6 - GearPanel applyState drops girls with non-finite stats

- **Fault / gap:** GearPanel applyState accepted girls whose health, charge or dustPerHit was NaN or infinite, so the detail row printed nan or inf and the stat math went bad.
- **Fix:** applyState now requires finite health, charge and dustPerHit before adding a girl, in BETA and the map copy.
- **Test:** `scripts/test/test_world_pass9_round06.py` failed first (1 failure), then passed (OK).
- **New vs passes 1-8:** New: GearPanel girl stat finite guard; passes 1 to 8 never checked health, charge or dustPerHit for finiteness.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 7 - GemkinPanel openPanel guards non-string answer.line

- **Fault / gap:** GemkinPanel openPanel assigned answer.line with `or`, so a non-string line (number or table) reached note.Text and errored or coerced in the Gemkin panel.
- **Fix:** openPanel now uses answer.line only when it is a string, otherwise the Gemkin count fallback, in BETA and the map copy.
- **Test:** `scripts/test/test_world_pass9_round07.py` failed first (1 failure), then passed (OK).
- **New vs passes 1-8:** New: GemkinPanel answer.line type guard; round 5 of pass 1 only fixed upgrade note line, not openPanel.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 8 - TravelDoors portal loop rejects non-BasePart root

- **Fault / gap:** The TravelDoors portal nearest-player loop read (root :: any).Position after finding any child named HumanoidRootPart, so a Folder or malformed child errored the portal step.
- **Fix:** startPortalLoop nils a non-BasePart root before the nearest-player distance, in BETA and the map copy.
- **Test:** `scripts/test/test_world_pass9_round08.py` failed first (1 failure), then passed (OK).
- **New vs passes 1-8:** New: TravelDoors portal nearest-player root type guard; pass 8 round 14 was SprintBar only.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 9 - SeamRush freeSpot validates FIRST_SPOT as finite Vector3

- **Fault / gap:** SeamRush freeSpot returned SeamRush.FIRST_SPOT without checking its type or finite components, so a bad capture hook value went into buildVein.
- **Fix:** freeSpot now validates FIRST_SPOT is a finite Vector3 and otherwise falls through to a normal spot, in BETA and the map copy.
- **Test:** `scripts/test/test_world_pass9_round09.py` failed first (1 failure), then passed (OK).
- **New vs passes 1-8:** New: SeamRush FIRST_SPOT finite Vector3 guard restored and tested; passes 1 to 8 never audited FREE_SPOT.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 10 - AreaLight start is idempotent and sets started after check

- **Fault / gap:** AreaLight start had no started guard, so a second call destroyed and rebuilt HG_AreaLight and reset the reported light count.
- **Fix:** Light.start now returns early once started and sets started only after the build and Light.check(), in BETA and the map copy.
- **Test:** `scripts/test/test_world_pass9_round10.py` failed first (1 failure), then passed (OK).
- **New vs passes 1-8:** New: AreaLight idempotent guard set after Light.check(); pass 8 never touched AreaLight.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 11 - TreeDepthClient canopyOver validates HG_TreeBase Vector3

- **Fault / gap:** TreeDepthClient canopyOver read p:GetAttribute("HG_TreeBase") and used b.X/b.Z directly, so a non-Vector3 or NaN/infinite attribute produced a bad distance and picked the wrong canopy.
- **Fix:** canopyOver now accepts HG_TreeBase only when it is a Vector3 with finite X, Y and Z, otherwise falls back to p.Position, in BETA and the map copy.
- **Test:** `scripts/test/test_world_pass9_round11.py` failed first (1 failure), then passed (OK).
- **New vs passes 1-8:** New: TreeDepthClient HG_TreeBase attribute finite guard in canopyOver; pass 8 never audited tree depth.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 12 - SeamWalk normalizes non-table seams arguments

- **Fault / gap:** SeamWalk.clearance, next and pullOut passed seams straight to ipairs or seams or {}, so a string, number or other non-table argument errored.
- **Fix:** Each entry point now normalizes a non-table seams argument to an empty table before any read, in BETA and the map copy.
- **Test:** `scripts/test/test_world_pass9_round12.py` failed first (1 failure), then passed (OK).
- **New vs passes 1-8:** New: SeamWalk non-table seams guard in all three entry points; pass 8 never touched SeamWalk.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 13 - WalletLogic rejects non-number and non-finite amounts

- **Fault / gap:** WalletLogic.spend called math.floor(amount) before the type check so a string or table amount errored, and add/spend accepted math.huge or -math.huge into the balance.
- **Fix:** add and spend now validate amount is a finite number greater than zero before any math.floor or balance arithmetic, in BETA and the map copy.
- **Test:** `scripts/test/test_world_pass9_round13.py` failed first (1 failure), then passed (OK).
- **New vs passes 1-8:** New: WalletLogic finite amount guard and type-before-floor order; pass 8 never audited wallet arithmetic.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 14 - DeepWellClient rejects a malformed single pull result

- **Fault / gap:** DeepWellClient single pull read result.girl.name/id/role/line and result.pityAfter.A/S without checking shape, so a malformed server result errored inside the pcall and left the reveal half drawn.
- **Fix:** pull1 now returns with a retry note when result.girl is not a table, rank or girl fields are not strings, or pityAfter fields are not numbers, before drawing or applying state, in BETA and the map copy.
- **Test:** `scripts/test/test_world_pass9_round14.py` failed first (1 failure), then passed (OK).
- **New vs passes 1-8:** New: DeepWellClient single-result shape guard; pass 8 never touched DeepWellClient.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 15 - DayCycle setHour sanitizes hour before math.clamp

- **Fault / gap:** DayCycle.setHour ran math.clamp on the hour before checking finiteness, so +inf clamped to 24 and -inf clamped to 0 and froze midnight instead of the 12 fallback.
- **Fix:** setHour now sanitizes raw tonumber(hour) (NaN and +/-inf to 12) before math.clamp, in BETA and the map copy.
- **Test:** `scripts/test/test_world_pass9_round15.py` failed first (1 failure), then passed (OK).
- **New vs passes 1-8:** New: DayCycle setHour clamp-order fault; pass 8 never audited setHour.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 16 - TalkBox saves a fallback walk speed when current speed is invalid

- **Fault / gap:** TalkBox stopWalk and watch saved savedWalk only when WalkSpeed was positive and finite, so a character with WalkSpeed 0, nil or NaN got no saved speed and stayed frozen at 0 after the talk closed.
- **Fix:** stopWalk and watch now save FALLBACK_WALK 18 when current WalkSpeed is invalid, in BETA and the map copy.
- **Test:** `scripts/test/test_world_pass9_round16.py` failed first (1 failure), then passed (OK).
- **New vs passes 1-8:** New: TalkBox invalid WalkSpeed fallback restored; pass 8 never audited TalkBox speed restore.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 17 - CloseButton normalizes non-finite y to INSET

- **Fault / gap:** CloseButton.make passed y straight to UDim2, so a NaN or infinite y placed the close button off screen and made it untappable.
- **Fix:** make now resets a non-number or non-finite y to CloseButton.INSET before the existing position line, in BETA and the map copy.
- **Test:** `scripts/test/test_world_pass9_round17.py` failed first (1 failure), then passed (OK).
- **New vs passes 1-8:** New: CloseButton y finite guard; pass 8 never touched CloseButton.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 18 - GirlCompanions root requires a BasePart

- **Fault / gap:** GirlCompanions.root returned any child named HumanoidRootPart, so a Folder or non-BasePart root reached root.CFrame every frame and errored the companion update.
- **Fix:** root now returns only a BasePart HumanoidRootPart and nil otherwise, in BETA and the map copy.
- **Test:** `scripts/test/test_world_pass9_round18.py` failed first (1 failure), then passed (OK).
- **New vs passes 1-8:** New: GirlCompanions root BasePart guard; pass 8 round 14 was SprintBar only.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 19 - DayCycle heartbeat ignores non-finite HG_HoldHour

- **Fault / gap:** DayCycle Heartbeat read HG_HoldHour with tonumber and tested if held, so NaN or infinite held was truthy and applied every tick instead of running the clock.
- **Fix:** Heartbeat now ignores a NaN or +/-infinite held hour and falls through to the normal clock, in BETA and the map copy.
- **Test:** `scripts/test/test_world_pass9_round19.py` failed first (1 failure), then passed (OK).
- **New vs passes 1-8:** New: DayCycle heartbeat non-finite hold guard; pass 8 never audited the hold attribute loop.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 20 - GuidePanel draw unlocks only boolean true live.unlocked

- **Fault / gap:** GuidePanel draw used live.unlocked and entryLive.unlocked directly as truthy, so a server value like the string "false" or 0 unlocked locked floors and tabs.
- **Fix:** draw now treats only boolean true as unlocked for the page and floor tabs, in BETA and the map copy.
- **Test:** `scripts/test/test_world_pass9_round20.py` failed first (1 failure), then passed (OK).
- **New vs passes 1-8:** New: GuidePanel boolean true unlock check; pass 8 round 7 only changed the buyFloor answer line.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Close-out - 20 of 20 pass 9 rounds fixed

- **Status:** 20 of 20 rounds done, each with a failing test first, a BETA fix synced byte-identical to the map copy, a focused test to green, a `world pass 9` ledger row with the real commit hash, proof under `captures/world-audit-pass9/round-NN/`, and a `claim holds;` heading. All TEST ONLY, 0 Studio Play frames, no save or publish. Round 15 has follow-up commit `4957f83c` that keeps the `h` finite guard after `math.clamp` for pass 8 compatibility.
- **Scope and new vs passes 1 to 8:** each round section above names its own new fault. Rounds cover HUD/UI text guards (QualityClient panelWidth, GearPanel girl stats, GemkinPanel answer line, HudClient currency, DeepWellClient pull result, GuidePanel boolean unlock), prompts/door/portal guards (ToolInput cooldown, Ultimate fire clocks, TravelDoors portal root), seam and tree helpers (SeamRush FIRST_SPOT, SeamWalk seams table, TreeDepthClient tree base), lighting/day cycle (AreaLight started guard, DayCycle setHour clamp order and heartbeat hold), movement/talk/close safety (VillageSnipeHud root, TalkBox fallback walk 18, CloseButton y, GirlCompanions root, WalletLogic finite amounts). Rounds 4, 7, 9, 15, 16, 19 and 20 restore guards lost in v794 or in origin HUD rewrites; no two rounds share a fault.
- **Checks:** focused pass 9 rounds R1-R20: 20 tests OK; related pass 1-8 and UI contract tests OK. `python3 scripts/queue_check.py`: QUEUE OK (4 queues). `python3 scripts/proof_ledger.py --check`: OK (0 PLAY FRAME rows, 4 PC ONLY rows, 2147 TEST ONLY rows). Full suite: 5180 tests in 93.961s, 96 failures, 1 error, skipped 1836. `python3 scripts/maintain.py --check`: exit 1 (same full-suite failures). `python3 scripts/maintain.py --write` was NOT run because the full suite is not green.
- **Remaining failures (not pass 9):** none of the 20 `scripts/test/test_world_pass9_roundNN.py` tests fail. The 96 failures + 1 error are grouped as 89 card tests, 2 count-mirror tests, 3 world tests, 1 map test, 1 pickaxe test and 1 footsteps test. Origin commit `0b30f7d8` (Map audit round 16) replaced nine BETA HUD/FieldBag files (GemkinPanel, GirlCardsClient, GuidanceHud, GuidePanel, MineLifeClient, UltimateBar, VillageSnipeHud, HudLayout, FieldBag) with older CRLF copies, breaking map parity and 89 card tests plus UltimateBar world tests. Pass 9 restored BETA VillageSnipeHud from its map copy and kept origin BETA plus fix for GemkinPanel and GuidePanel; other-lane files and tests were left alone. The 2 count-mirror failures are README/progress feed saying 5020 tests while the suite holds 5180.
- **Next steps:** the map audit lane must fix or revert `0b30f7d8` and restore BETA/map parity for its HUD files; the pickaxe lane must align `test_pickaxe_pass8_round11`; the movement lane must check the footsteps failure. Once the full suite is green, run `python3 scripts/maintain.py --write` to mirror 5180 tests and `python3 scripts/maintain.py --check` to confirm.
- **Studio Play checklist (owed on TahaLaptop, TEST ONLY):**
  - [ ] Open SETTINGS, GEAR and GEMKIN: rows show finite numbers, Gemkin line reads text, panel opens without Output errors.
  - [ ] Tap a tool and fire the ultimate: cooldown and charge never stick or spam; HUD chips show numbers not nan/inf.
  - [ ] Walk to a travel door and near a portal: glow and hum follow the nearest player; no error from a malformed root.
  - [ ] Start a seam rush and walk the seam floor: first spot is valid, AreaLight builds once, creatures stay clear of seams.
  - [ ] Talk to an NPC and close: player walks again (fallback 18 when speed was invalid); close buttons sit top right; Guide locked floors stay locked until purchased; Deep Well pull x1 draws cleanly.
  - [ ] Re-check all items in Studio Play on TahaLaptop; 0 Play frames recorded here.
