# WORLD-AUDIT-PASS4 - world / walk-around lane, Pass 4

Pass 4 of the world / walk-around lane, starting from current main after the pass 3 close-out (`1af45494`) and current main sync (`319bb349`). All passes stay TEST ONLY; the Studio Play checklist stays owed on TahaLaptop.

- **Proof level:** TEST ONLY. **0 Studio Play frames** in this pass. No save, no publish.
  `SAVE-LOCK.md` untouched. Boofy's 13 read-only files and other lanes' files untouched.
- **Baseline:** v794 (`99b0e966`), R6 only, joint C0 only, never `Right Shoulder.Transform`, no R15.
- **Method:** 20 fresh rounds. Each round writes a failing test first, makes a real fix, runs the
  focused test to green, records the round here, adds a `docs/PROOF-LEDGER.md` row, posts a
  `FROM: BUCK` `claim holds;` heading in Central time, and pushes to `main`.

## Round 1 - Map Top travel door lamp brightness lowered below glare

- **Fault / gap:** Map-only `Server/Top/HG_TravelDoors.luau` still built its door gem PointLight at Brightness 1.4 and Range 20, so the live map top door script could bloom hot at night even after the shared TravelDoors source was lowered in pass 3.
- **Fix:** Lowered the Top HG_TravelDoors door lamp Brightness to 1.15 in the map top script; kept Range 20, Cfg.code.gem colour, shadows off, non-colliding/non-touch gem and the handle prompt contract unchanged.
- **Test:** `scripts/test/test_world_pass4_round1.py` failed first (2 tests, 1 failure), then passed (2 tests OK).
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 2 - BETA DeepWellClient bounded findWait and remotes early return

- **Fault / gap:** BETA `DeepWellClient.luau` still used an unbounded `while not found do` loop for `findWait`, so a missing `DeepWellRemotes` or remote could hang the client forever instead of leaving the rest of the HUD running.
- **Fix:** Replaced BETA `findWait` with the map's bounded `tries` loop returning nil, added the 30-try `DeepWellRemotes` early return and 5-try waits for GetState/Pull/Open, matching the map copy.
- **Test:** `scripts/test/test_world_pass4_round2.py` failed first (2 tests failed first), then passed (2 tests OK).
- **Proof:** TEST ONLY, 0 Studio Play frames.

<!-- NEXT-ROUND -->
