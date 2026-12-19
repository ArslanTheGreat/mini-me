# Map audit pass 57 proofs (TEST ONLY)

Pass 57 is 20 fresh TEST ONLY rounds for map sound lanes on main `d9f534ebd`, claimed with a Central-time `FROM: BUCK` heading before source edits. Fix/tests commit `78ae80b5c`. The targets: fix BETA `GaleWind.luau:44` stray `end` and sync the map copy; add one TravelDoors pass sound per accepted door pass with separate ride and walk cues; make ZoneSoundscape stop the old zone loop and start the new zone loop once on a zone change; add one DayCycle phase transition sound that plays once per phase and never replays on start or rejoin into an already changed phase. Scope: non-mine map sound lanes only. Mine, mine mouth, seams, seam colours and payout were not touched. Boofy's 13 read-only HUD files, `Pickaxe.luau`, `Tools.luau`, `PickaxeJuice.luau` and movement were not touched; no Studio writes, save or publish.

Pairs: `GaleWind.luau`, `TravelDoors.luau` and `DayCycle.luau` are byte-identical in BETA and map. `ZoneSoundscape.luau` is map-only (`projects/hidden-gems/src/client/ZoneSoundscape.luau`) and has no BETA copy. One stale movement pin was refreshed tests only: `scripts/test/test_movement_pass29_round18.py` expected the old invalid `else {} end` text.

Checks:
- Failing first: `fail-first.log` -> `Ran 20 tests in 0.005s FAILED (failures=14, errors=6)`; all 20 new tests failed before the fixes.
- Focused pass 57: `focused.log` -> `Ran 20 tests in 0.002s OK`.
- Real Luau proof for BETA GaleWind: `gale-headless-proof.log` -> `GALE BETA HEADLESS PROOF OK` (`.tools/luau` runs BETA GaleWind and calls `Gale.play` with valid, zero and infinite seconds).
- Refreshed pin: `pins-refreshed.log` -> `Ran 2 tests in 0.120s OK`.
- Own-lane pins: `own-lane.log` -> `Ran 180 tests in 0.027s OK`.
- Map suite: `map-suite.log` -> `Ran 1881 tests in 0.920s OK (skipped=825)`, 0 failures, 0 errors.
- Related files: `related.log` -> `Ran 63 tests in 0.622s OK (skipped=14)`.
- Luau parse check on edited files: `luau-parse.log` has 0 SyntaxError lines (unknown Roblox globals only). Existing outside-lane parse errors in `FootIK.luau`, `Locomotion.luau` and `PlayerMoves.luau` are reported only, not edited.
- Count mirror: 10089 after origin `362f7a349` merge keeping both sides (origin 10069 + 20 pass 57 tests; card audit pass 61, Pickaxe Feel pass 98 and NPC pass 56 landed from origin).
- Proof rounds `round-01` to `round-20` each hold `report.md`, `evidence.json` and `checks.log`. 20 `map pass 57` TEST ONLY ledger rows. Doc `docs/MAP-AUDIT-PASS57.md`.
- Real Studio Play proof on TahaLaptop is owed: 0 Studio Play frames in this cloud chat.
