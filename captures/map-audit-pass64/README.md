# Map audit pass 64 proofs (TEST ONLY)

Pass 64 is 20 fresh TEST ONLY rounds for the map lanes on main `1d6ef91de`, claimed with a Central-time `FROM: BUCK` heading before edits. Fix/tests commit `1c2737ef1`. Targets: (1) every door names its real destination (Wellmouth, Hollow Lanterns, Lost Meridian), no stale wrong name and no useless prompt; (2) a destination that will not load fails the pass, tells the player plainly, leaves no stuck travelling state, no frozen input and no cooldown; (3) the 8 second cooldown as the player sees it: no wait signal or countdown, reported as a UX gap for Arslan with the cheapest small fix; (4) arrival cue once and a short arrival hold so the player cannot immediately bounce back through the arrival door. Scope: map lanes only. Mine, mine mouth, seams, colours and payout were not touched. Movement stayed closed; `FootIK.luau`, `Locomotion.luau` and `PlayerMoves.luau` parse errors are reported only and were not edited. Boofy's 13 read-only HUD files, `Pickaxe.luau`, `Tools.luau` and `PickaxeJuice.luau` were untouched. TEST ONLY, 0 Studio Play frames, no Studio writes, no save, no publish.

Pairs: `projects/hidden-gems/Server/TravelDoors.luau` and `projects/hidden-gems-beta/src/server/TravelDoors.luau` are byte-identical after the same pass 64 failure and arrival changes in both copies; there is no origin BETA-only mine block in this file, so no BETA/map difference applies. `TravelDoorsClient.luau` was read for the UX report and not edited; client map and BETA copies are unchanged.

Checks:
- Failing first: `fail-first.log` -> `Ran 20 tests in 0.006s FAILED (failures=4, errors=15)`; all 20 new tests failed before the proof logs and source edits.
- Focused pass 64: `focused.log` -> `Ran 20 tests in 0.002s OK`.
- Target 1 prompt proof: `real-proof.log` -> `PROMPT_NAMES_WELLMOUTH=OK`, `PROMPT_NAMES_HOLLOW=OK`, `PROMPT_NAMES_LOST=OK`; all six doors name the real destination, ActionText is Travel, `STALE_WRONG_NAME=0`, `EMPTY_PROMPT=0`, `STALE_PROMPTS=0`, `PROMPT_ACTION_USEFUL=1`. Target already correct, no source edit.
- Target 2 failed destination proof: `failed-destination-proof.log` -> `PASS64 FAILED DESTINATION PROOF OK`; TeleportInitFailed with options nil ended `FAIL_STATE=refused`, `FAIL_NOTE=This route is not open yet.`, `FAIL_OPTIONS_NIL=1`, `NO_STUCK_TRAVEL=1`, `NO_COOLDOWN_AFTER_FAIL=1`, `NO_FROZEN_INPUT=1`, next door at same clock `NEXT_DOOR_TRAVELS=1`, `NEXT_DOOR_CUES=1`.
- Target 3 cooldown UX: report in `docs/MAP-AUDIT-PASS64.md` and markers in `real-proof.log` -> `COOLDOWN_SIGNAL: NONE`, `COOLDOWN_COUNTDOWN: NONE`, `COOLDOWN UX GAP REPORTED=1`, `UX_GAP_REPORTED=1`. UX gap for Arslan with cheapest small fix; no source edit.
- Target 4 arrival proof: `arrival-proof.log` -> `PASS64 ARRIVAL PROOF OK`; `ARRIVAL_CUE_PLAYS=1`, `ARRIVAL_CUE_ONCE=1`, `ARRIVAL_HOLD_BLOCKS=1`, `ARRIVAL_HOLD_SECONDS=1.5`, `ARRIVAL_ACCEPT_AT_HOLD=1`, `RESPAWN_CUE_STILL=1`; cue plays once on arrival, hold blocks at 0.5 s, door works at 1.5 s and respawn does not replay cue.
- Combined real proof `real-proof.log` holds all four targets with `PASS64 REAL PROOF OK`. Proof scripts are the `*.luau` files in this folder.
- Pass 63 focused 20 OK; pass 62 focused 20 OK; pass 61 focused 20 OK; pass 60 focused 20 OK; pass 59 focused 20 OK; pass 58 focused 20 OK; pass 57 focused 20 OK.
- Map suite: `map-suite.log` -> `Ran 2021 tests in 1.089s OK (skipped=825)`, 0 failures, 0 errors.
- Luau parse check on edited TravelDoors and client files: `luau-parse.log` has 0 SyntaxError lines (unknown Roblox globals only). Existing outside-lane parse faults reported only.
- Count mirror: 10675 (origin 10655 + 20) before any late origin merge.
- Proof rounds `round-01` to `round-20` each hold `report.md`, `evidence.json` and `checks.log`; 20 `map pass 64` TEST ONLY ledger rows; doc `docs/MAP-AUDIT-PASS64.md`.
- Real Studio Play proof on TahaLaptop is owed: 0 Studio Play frames in this cloud chat.
