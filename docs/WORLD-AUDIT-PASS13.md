# WORLD-AUDIT-PASS13 - world / walk-around lane, Pass 13

Pass 13 of the world / walk-around lane, starting from the newest fetched main (`8465b947`, after pass 12 close `3e7df7d1`; pass 13 was free when claimed). All passes stay TEST ONLY; the Studio Play checklist stays owed on TahaLaptop.

- **Proof level:** TEST ONLY. **0 Studio Play frames** in this pass. No save, no publish. `SAVE-LOCK.md` untouched. Boofy's read-only files and other lanes' files untouched.
- **Baseline:** v794, R6 only, joint C0 only, never `Right Shoulder.Transform`, no R15.
- **Method:** 20 fresh rounds in scope: HUD, buttons, solid collision, prompts, travel doors, seam floor and rush, lighting, guide/cards, talk/photo mode, bag/gear, wallet and claim. Each round writes a failing test first, makes a real fix, runs the focused test to green, syncs the map copy byte-identical (map-only branches kept), records the round here, adds a `docs/PROOF-LEDGER.md` row, records proof under `captures/world-audit-pass13/round-NN/`, posts a `FROM: BUCK` `claim holds;` heading, and pushes to `main`.
- **New in pass 13 vs passes 1 to 12:** every round names a fresh fault and source line not fixed by passes 1 to 12. Pass 13 covers WalletLogic.balance raw value, SeamWalk.pullOut non-finite home, SprintBar pcall character root, FindGround non-finite plinth position, DayCycle HOLD attribute type, MoodLight MoodOff boolean, VillageReveal camera signal method, HudClient non-table panel, GearPanel socket id type, GuidePanel validFloor value type, TravelDoorsClient showLine text type, SeamRush paid SeamTier type, Claim player and plot argument types, RusticLook flickerStart idempotence, PhotoHelper target position finiteness, Landing character Instance guard, SeamRush.start cavern table, DayCycle.preset hour type, PhotoModeClient non-Instance hide entry and AreaLight invalid host skip.

## Round 1 - WalletLogic.balance sanitizes raw stored value

- **Fault / gap:** balance() returned wallet[kind] or 0, so a string, table or NaN stored value passed straight through the typed number to HUD callers.
- **Fix:** balance() now returns 0 unless wallet[kind] is a finite number, in BETA and the map copy; both copies byte-identical.
- **Test:** `scripts/test/test_world_pass13_round01.py` failed first (1 failure), then passed (OK).
- **New vs passes 1-12:** Pass 12 round 1 fixed held(); balance() itself was never guarded.
- **Proof:** TEST ONLY, 0 Studio Play frames. Fix commit `e5839569`.

## Round 2 - SeamWalk.pullOut falls back to 0,0,0 for non-finite home

- **Fault / gap:** pullOut returned hx, hz even when the home point was NaN or infinite, teleporting the body to an unusable point.
- **Fix:** pullOut returns home only when hx and hz are finite numbers, else 0, 0, in BETA and the map copy; both copies byte-identical.
- **Test:** `scripts/test/test_world_pass13_round02.py` failed first (1 failure), then passed (OK).
- **New vs passes 1-12:** Pass 12 round 2 fixed next() start point; pullOut home finiteness was never checked.
- **Proof:** TEST ONLY, 0 Studio Play frames. Fix commit `e5839569`.

## Round 3 - SprintBar.update reads character root in pcall

- **Fault / gap:** update() read character:FindFirstChild("HumanoidRootPart") unprotected, so a missing or non-Instance character errored the HUD loop.
- **Fix:** update() reads the root inside pcall and clears root on error before the BasePart check, in BETA and the map copy; both copies byte-identical.
- **Test:** `scripts/test/test_world_pass13_round03.py` failed first (1 failure), then passed (OK).
- **New vs passes 1-12:** Pass 12 did not touch SprintBar; no earlier pass wrapped the character root read.
- **Proof:** TEST ONLY, 0 Studio Play frames. Fix commit `e5839569`.

## Round 4 - FindGround.start skips non-finite plinth position

- **Fault / gap:** start() passed non-finite plinth X, Y or Z straight into CFrame and step building, so a bad plinth position broke the probe.
- **Fix:** start() skips any plinth whose X, Y or Z is not a finite number before building step, lips or probe, in BETA and the map copy; both copies byte-identical.
- **Test:** `scripts/test/test_world_pass13_round04.py` failed first (1 failure), then passed (OK).
- **New vs passes 1-12:** Pass 12 round 5 fixed plinth self-ground; the plinth position finiteness guard is new.
- **Proof:** TEST ONLY, 0 Studio Play frames. Fix commit `e5839569`.

## Round 5 - DayCycle.start guards HOLD attribute type

- **Fault / gap:** start() passed the raw HOLD attribute straight to tonumber, so a table or boolean attribute errored the cycle start.
- **Fix:** start() checks rawHold is a number or string before tonumber, keeping default hold on bad type, in BETA and the map copy; both copies byte-identical.
- **Test:** `scripts/test/test_world_pass13_round05.py` failed first (1 failure), then passed (OK).
- **New vs passes 1-12:** Pass 12 round 6 made HG_DarkZone boolean true; the HOLD type check is new. Rounds 5 and 18 share the DayCycle source commit.
- **Proof:** TEST ONLY, 0 Studio Play frames. Fix commit `e5839569`.

## Round 6 - MoodLight requires boolean true for HG_MoodOff

- **Fault / gap:** start() and refresh() treated any truthy HG_MoodOff attribute as off, so a string or number disabled mood lighting.
- **Fix:** start() and refresh() require HG_MoodOff == true before returning, in BETA and the map copy; both copies byte-identical.
- **Test:** `scripts/test/test_world_pass13_round06.py` failed first (1 failure), then passed (OK).
- **New vs passes 1-12:** Pass 12 round 7 fixed MoodLight negative caps; the MoodOff attribute type guard is new.
- **Proof:** TEST ONLY, 0 Studio Play frames. Fix commit `d41a896c`.

## Round 7 - VillageReveal.bindCamera checks GetPropertyChangedSignal

- **Fault / gap:** bindCamera connected camera.ViewportSize without checking the camera had GetPropertyChangedSignal, erroring on a minimal camera object.
- **Fix:** bindCamera checks camera.GetPropertyChangedSignal is a function before connecting ViewportSize, in BETA and the map copy; both copies byte-identical.
- **Test:** `scripts/test/test_world_pass13_round07.py` failed first (1 failure), then passed (OK).
- **New vs passes 1-12:** Pass 12 did not touch VillageReveal; no earlier pass guarded the camera signal method.
- **Proof:** TEST ONLY, 0 Studio Play frames. Fix commit `d41a896c`.

## Round 8 - HudClient.placeStrip guards non-table panel

- **Fault / gap:** placeStrip read p.resources straight away, so a non-table panel argument errored before layout.
- **Fix:** placeStrip returns early unless type(p) == "table" before H.pinLeft, in BETA and the map copy; both copies byte-identical.
- **Test:** `scripts/test/test_world_pass13_round08.py` failed first (1 failure), then passed (OK).
- **New vs passes 1-12:** Pass 12 round 9 fixed panel line entries; the non-table placeStrip guard is new.
- **Proof:** TEST ONLY, 0 Studio Play frames. Fix commit `d41a896c`.

## Round 9 - GearPanel row button requires string socket id

- **Fault / gap:** the row button invoked the remote with any socket id, so a non-string or empty id reached the server.
- **Fix:** the row button requires a non-empty string socket id before InvokeServer, in BETA and the map copy; both copies byte-identical.
- **Test:** `scripts/test/test_world_pass13_round09.py` failed first (1 failure), then passed (OK).
- **New vs passes 1-12:** Pass 12 round 11 fixed stale tabs; socket id type validation is new.
- **Proof:** TEST ONLY, 0 Studio Play frames. Fix commit `d41a896c`.

## Round 10 - GuidePanel.validFloor guards value type

- **Fault / gap:** validFloor passed any value to tonumber, so a table value errored the guide panel floor check.
- **Fix:** validFloor returns nil unless the value is a number or string before tonumber, in BETA and the map copy; both copies byte-identical.
- **Test:** `scripts/test/test_world_pass13_round10.py` failed first (1 failure), then passed (OK).
- **New vs passes 1-12:** Pass 12 did not touch GuidePanel.validFloor; its value type guard is new.
- **Proof:** TEST ONLY, 0 Studio Play frames. Fix commit `d41a896c`.

## Round 11 - TravelDoorsClient.showLine guards text type

- **Fault / gap:** showLine passed text straight to a text label, so a nil or non-string prompt text errored instead of showing the fallback.
- **Fix:** showLine uses FALLBACK unless type(text) == "string", in BETA and both map copies; the Client/Top map variant keeps its own branch plus the same guard.
- **Test:** `scripts/test/test_world_pass13_round11.py` failed first (1 failure), then passed (OK).
- **New vs passes 1-12:** Pass 12 round 15 guarded TravelDoors sourceId; the client showLine text type guard is new.
- **Proof:** TEST ONLY, 0 Studio Play frames. Fix commit `6497ffc2`.

## Round 12 - SeamRush.paid sanitizes SeamTier type

- **Fault / gap:** paid read workspace.GetAttribute("SeamTier") straight into a NAMES lookup, so a non-string attribute fell through an unintended path.
- **Fix:** paid reads rawTier and falls back to timber unless it is a string present in SeamRush.NAMES, in BETA and the map copy; both copies byte-identical.
- **Test:** `scripts/test/test_world_pass13_round12.py` failed first (1 failure), then passed (OK).
- **New vs passes 1-12:** Pass 12 round 14 added forced tier validation; the paid attribute type guard is new. Rounds 12 and 17 share the SeamRush source commit.
- **Proof:** TEST ONLY, 0 Studio Play frames. Fix commit `6497ffc2`.

## Round 13 - Claim.claim guards player and plot types

- **Fault / gap:** claim called plot owner checks without confirming player was an Instance and plot was a table, erroring on bad arguments.
- **Fix:** claim returns false unless player is an Instance and plot is a table before reading plot.owner, in BETA and the map copy; both copies byte-identical.
- **Test:** `scripts/test/test_world_pass13_round13.py` failed first (1 failure), then passed (OK).
- **New vs passes 1-12:** Pass 12 rounds 17 and 20 guarded collect pending and simulateReturn hours; claim argument types are new.
- **Proof:** TEST ONLY, 0 Studio Play frames. Fix commit `6497ffc2`.

## Round 14 - RusticLook.flickerStart is idempotent

- **Fault / gap:** flickerStart connected a new Heartbeat loop on every call, so repeated starts stacked loops and brightness steps.
- **Fix:** flickerStart sets a flickerStarted flag and returns on later calls, in BETA and the map copy; both copies byte-identical.
- **Test:** `scripts/test/test_world_pass13_round14.py` failed first (1 failure), then passed (OK).
- **New vs passes 1-12:** Pass 12 round 18 fixed repaint counters; flickerStart idempotence is new.
- **Proof:** TEST ONLY, 0 Studio Play frames. Fix commit `6497ffc2`.

## Round 15 - PhotoHelper.shoot rejects non-finite target position

- **Fault / gap:** shoot accepted a target whose Position was NaN or infinite and fed it into the camera offset math.
- **Fix:** shoot checks target.Position is a finite Vector3 (X, Y and Z finite) before camera math, in BETA and the map copy; both copies byte-identical.
- **Test:** `scripts/test/test_world_pass13_round15.py` failed first (1 failure), then passed (OK).
- **New vs passes 1-12:** Pass 12 round 4 clamped shot distance and height; target position finiteness is new.
- **Proof:** TEST ONLY, 0 Studio Play frames. Fix commit `6497ffc2`.

## Round 16 - Landing.landed guards character Instance

- **Fault / gap:** landed called character:FindFirstChildOfClass on a missing or non-Instance character, erroring the landing check.
- **Fix:** landed returns nil unless character is an Instance before FindFirstChildOfClass, in BETA and the map copy; both copies byte-identical.
- **Test:** `scripts/test/test_world_pass13_round16.py` failed first (1 failure), then passed (OK).
- **New vs passes 1-12:** Pass 12 did not touch Landing.landed; the character Instance guard is new.
- **Proof:** TEST ONLY, 0 Studio Play frames. Fix commit `cb7d0a4a`.

## Round 17 - SeamRush.start guards cavern table

- **Fault / gap:** start() read cavern.TIERS directly, so a missing or non-table cavern errored before the tier loop.
- **Fix:** start() requires type(cavern) == "table" and type(cavern.TIERS) == "table" before reading tiers, in BETA and the map copy; both copies byte-identical.
- **Test:** `scripts/test/test_world_pass13_round17.py` failed first (1 failure), then passed (OK).
- **New vs passes 1-12:** Pass 12 round 14 tightened SeamRush forced tiers; the cavern argument guard in start is new. Test added on top of the round 12 SeamRush source commit.
- **Proof:** TEST ONLY, 0 Studio Play frames. Fix commit `cb7d0a4a`.

## Round 18 - DayCycle.preset guards hour type

- **Fault / gap:** preset() passed any hour value to tonumber, so a table or boolean hour produced nil arithmetic.
- **Fix:** preset() accepts only number or string hour before tonumber, else sets hour to 0, in BETA and the map copy; both copies byte-identical.
- **Test:** `scripts/test/test_world_pass13_round18.py` failed first (1 failure), then passed (OK).
- **New vs passes 1-12:** Pass 12 round 6 fixed DayCycle.apply HG_DarkZone; preset hour type guard is new. Test added on top of the round 5 DayCycle source commit.
- **Proof:** TEST ONLY, 0 Studio Play frames. Fix commit `cb7d0a4a`.

## Round 19 - PhotoModeClient.hideOne ignores non-Instance entries

- **Fault / gap:** hideOne indexed hidden[d] and called d:IsA without a first Instance type check, so a malformed entry in the hide pass errored before the billboard or humanoid check.
- **Fix:** hideOne returns early unless typeof(d) == "Instance" before hidden or IsA, in BETA and the map copy; both copies byte-identical.
- **Test:** `scripts/test/test_world_pass13_round19.py` failed first (1 failure), then passed (OK).
- **New vs passes 1-12:** pass 8 round 9 added the late PlayerGui watcher and pass 11 round 3 fixed HG_PHOTO booleans; a non-Instance hideOne argument was never guarded. The newest main already had the TravelDoors doors guard from map pass 25 round 20, so this draft round was replaced with the fresh PhotoModeClient fault.
- **Proof:** TEST ONLY, 0 Studio Play frames. Fix commit `cb7d0a4a`.

## Round 20 - AreaLight Light.check skips invalid hosts

- **Fault / gap:** Light.check processed non-Instance or destroyed host entries and errored calling methods on them.
- **Fix:** Light.check skips entries whose host is not an Instance or whose Parent is nil before reading lights, in BETA and the map copy; both copies byte-identical.
- **Test:** `scripts/test/test_world_pass13_round20.py` failed first (1 failure), then passed (OK).
- **New vs passes 1-12:** Pass 12 round 13 reset the light counter; invalid host skipping is new.
- **Proof:** TEST ONLY, 0 Studio Play frames. Fix commit `cb7d0a4a`.

## Close-out - 20 of 20 pass 13 rounds fixed

- **Status:** 20 of 20 rounds done, each with a failing test first (`scripts/test/test_world_pass13_roundNN.py`), a BETA fix synced to the map copy (byte-identical for all shared files; both TravelDoorsClient copies carry the showLine guard; HoleGrid untouched), a focused test to green, a `world pass 13` ledger row with the real commit hash, proof under `captures/world-audit-pass13/round-NN/` (report.md, evidence.json, checks.log) and a `claim holds;` heading. All TEST ONLY, 0 Studio Play frames, no save or publish. Fix commits: R1-R5 `e5839569`, R6-R10 `d41a896c`, R11-R15 `6497ffc2`, R16-R20 `cb7d0a4a`; close commit also merges back upstream map-lane guards in SeamRush, TravelDoors and Landing, and replaces draft round 19 (TravelDoors doors guard already present on newest main from map pass 25 round 20) with the fresh PhotoModeClient.hideOne guard. Started from newest fetched main `8465b947`.
- **Scope and new vs passes 1 to 12:** every round section above names its own new fault. Pass 13 covers WalletLogic.balance raw stored value, SeamWalk.pullOut non-finite home, SprintBar pcall character root, FindGround non-finite plinth position, DayCycle HOLD attribute type, MoodLight MoodOff boolean, VillageReveal camera GetPropertyChangedSignal, HudClient non-table panel, GearPanel socket id type, GuidePanel validFloor value type, TravelDoorsClient showLine text type, SeamRush paid SeamTier type, Claim player and plot argument types, RusticLook flickerStart idempotence, PhotoHelper target position finiteness, Landing character Instance guard, SeamRush.start cavern table, DayCycle.preset hour type, PhotoModeClient non-Instance hideOne entry and AreaLight invalid host skip. No two rounds share a fault and none repeats a pass 1 to 12 round.
- **Stale pins updated in the world lane:** `scripts/test/test_world_pass7_round18.py` (MoodLight OFF == true) and `scripts/test/test_world_pass8_round14.py` (SprintBar pcall character root). Only tests in the world lane were touched.
- **Checks:** focused pass 13 rounds R1-R20: 20 tests OK. Updated world pins and merged map-lane pins: 13 focused tests OK. World pass suite: 1 failure outside pass 13 (`test_world_pass3_round19`, TalkBox viewport pin, other lane). `python3 scripts/queue_check.py`: QUEUE OK (4 queues). `python3 scripts/proof_ledger.py --check`: OK (0 PLAY FRAME rows, 4 PC ONLY rows, 2866 TEST ONLY rows). Full suite: Ran 5981 tests in 108.181s, 4 failures, 0 errors, skipped 1836. `python3 scripts/maintain.py --check`: exit 1 (same full-suite failures); `maintain.py --write` was NOT run because the suite is not green and the count mirror is owned by the mirror chat.
- **Remaining failures (not pass 13):** none of the 20 `scripts/test/test_world_pass13_roundNN.py` tests fail. The 4 failures are: `test_count_mirror` feed and README say an old count while the suite holds 5981 tests (mirror chat owns it), `test_stamina` bars geometry pin (other lane), and `test_world_pass3_round19` TalkBox viewport pin expects the old direct `camera.ViewportSize` line now behind pcall (other lane; suite-pins fix chat).
- **Owed Studio Play checklist on TahaLaptop (0 frames this pass, TEST ONLY):** run each focused world pass 13 check in Studio Play; confirm WalletLogic balance with a bad saved value, non-finite seam home fallback, SprintBar with a missing character, bad plinth positions skipped, HOLD/preset bad attribute types, MoodOff boolean only, VillageReveal minimal camera, HudClient non-table panel, GearPanel bad socket id, GuidePanel bad floor value, TravelDoorsClient fallback prompt text, SeamRush bad SeamTier/cavern, Claim bad arguments, single RusticLook flicker loop, PhotoHelper bad target position, Landing missing character, PhotoModeClient bad hide entry and AreaLight invalid hosts. No save, no publish until the owner calls it.
