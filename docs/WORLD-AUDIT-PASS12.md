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

