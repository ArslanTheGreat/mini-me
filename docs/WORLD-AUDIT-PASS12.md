# WORLD-AUDIT-PASS12 - world / walk-around lane, Pass 12

Pass 12 of the world / walk-around lane, starting from the newest fetched main (`6dcb7344`, pass 11 closed on main and pass 12 was free). All passes stay TEST ONLY; the Studio Play checklist stays owed on TahaLaptop.

- **Proof level:** TEST ONLY. **0 Studio Play frames** in this pass. No save, no publish.
  `SAVE-LOCK.md` untouched. Boofy's read-only files and other lanes' files untouched.
- **Baseline:** v794, R6 only, joint C0 only, never `Right Shoulder.Transform`, no R15.
- **Method:** 20 fresh rounds in scope: HUD, buttons, solid collision, prompts, travel doors, seam floor and rush, lighting, guide/cards, talk/photo mode, bag/gear, wallet and claim. Each round writes a failing test first, makes a real fix, runs the focused test to green, syncs the map copy byte-identical (map-only branches kept), records the round here, adds a `docs/PROOF-LEDGER.md` row, records proof under `captures/world-audit-pass12/round-NN/`, posts a `FROM: BUCK` `claim holds;` heading, and pushes to `main`.
- **New in pass 12 vs passes 1 to 11:** every round names a fresh fault and source line not fixed by passes 1 to 11. Pass 12 covers raw wallet list values, SeamWalk non-finite start home, UltimateBar payload seconds type, PhotoHelper shot range clamps, FindGround plinth self-ground, DayCycle dark-zone attribute type, MoodLight negative light caps, RusticFinish folder guard, HudClient panel line entries, TalkBox UTF-8 truncation, GearPanel stale tabs, BagClient SnipeHud type, AreaLight light counter reset, SeamRush forced tier validation, TravelDoors sourceId type guard, WorldPaint paint-off attribute type, Claim collect pending finiteness, RusticLook repaint counters, HoleGrid inclusive mine bounds and Claim simulateReturn hours finiteness.

## Round 1 - WalletLogic.held sanitizes raw wallet values

- **Fault / gap:** `held()` passed `wallet[kind]` straight into `math.floor` and a positive test, so a string or table value errored the HUD list and a non-finite number printed inf.
- **Fix:** read `raw` and accept only a finite positive number before `math.floor`, in BETA and the map copy; both copies byte-identical.
- **Test:** `scripts/test/test_world_pass12_round01.py` failed first (1 failure), then passed (OK).
- **New vs passes 1-11:** pass 11 round 5 only guarded wallet and kind types in `add` and `spend`; neither pass touched `held`.
- **Proof:** TEST ONLY, 0 Studio Play frames. Fix commit `c5d2dd43`.

## Round 2 - SeamWalk.next returns home for a non-finite start point

- **Fault / gap:** next() returned 0, 0, "hold", 0 when px or pz was NaN or infinite, pulling a body to the origin instead of holding it at home.
- **Fix:** next() returns hx, hz, "hold", SeamWalk.clearance(hx, hz, seams) when home is finite, then falls back to 0, 0, in BETA and the map copy.
- **Test:** `scripts/test/test_world_pass12_round02.py` failed first (1 failure), then passed (OK).
- **New vs passes 1-11:** pass 11 round 1 fixed pullOut only; next kept the 0, 0 fallback and no pass touched it.
- **Proof:** TEST ONLY, 0 Studio Play frames. Fix commit `9946316f`.

## Round 3 - UltimateBar guards payload seconds type

- **Fault / gap:** the HG_Ultimate handler called tonumber(payload.seconds) directly, so a table or boolean seconds errored before Cinema.play could use its default.
- **Fix:** clear rawSeconds to nil unless it is a number or string before tonumber, in BETA and the map copy.
- **Test:** `scripts/test/test_world_pass12_round03.py` failed first (1 failure), then passed (OK).
- **New vs passes 1-11:** pass 11 round 10 guarded Cinema.play seconds; UltimateBar's payload read was never touched.
- **Proof:** TEST ONLY, 0 Studio Play frames. Fix commit `85030c26`.

## Round 4 - PhotoHelper clamps shot distance and height

- **Fault / gap:** shoot() accepted any finite distance and height, so a negative distance put the camera behind the target and a huge height put it out of the map.
- **Fix:** clamp distance to 2..200 and height to 0.5..50 after finiteNumber, in BETA and the map copy.
- **Test:** `scripts/test/test_world_pass12_round04.py` failed first (1 failure), then passed (OK).
- **New vs passes 1-11:** pass 10 round 9 only set IgnoreWater on the shoot rays; no pass clamped the shot range.
- **Proof:** TEST ONLY, 0 Studio Play frames. Fix commit `4e143368`.

## Round 5 - FindGround plinth check excludes the plinth itself

- **Fault / gap:** solidGroundAt for each find plinth excluded only the new folder, so the plinth part counted as ground and every plinth reported grounded over open air.
- **Fix:** probe below the plinth at Y - 0.4 for 1.0 and exclude both folder and plinth, in BETA and the map copy.
- **Test:** `scripts/test/test_world_pass12_round05.py` failed first (1 failure), then passed (OK).
- **New vs passes 1-11:** passes 1 to 11 never changed the FindGround ground probe.
- **Proof:** TEST ONLY, 0 Studio Play frames. Fix commit `cd45ec1b`.

## Round 6 - DayCycle.apply requires boolean true for HG_DarkZone

- **Fault / gap:** apply() stopped the surface clock on any truthy HG_DarkZone attribute, so a saved string or number attribute froze the surface light.
- **Fix:** require the attribute to be boolean true, in BETA and the map copy.
- **Test:** `scripts/test/test_world_pass12_round06.py` failed first (1 failure), then passed (OK).
- **New vs passes 1-11:** pass 11 round 14 fixed heartbeat dt and pass 10 round 1 fixed fill values; neither checked the dark-zone attribute type.
- **Proof:** TEST ONLY, 0 Studio Play frames. Fix commit `34dbf0ae`.

