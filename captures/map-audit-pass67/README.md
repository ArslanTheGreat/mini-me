# Map audit pass 67 proofs (TEST ONLY)

Pass 67 is 20 fresh TEST ONLY rounds for the map lanes on main `c7c55d0e3`, claimed with a Central-time `FROM: BUCK` heading before edits. Targets: (1) cooldown end while the card page stays open leaves no stale note and no `Wait 1`, and the next real press is correct; (2) door A then B then A inside one cooldown shows exactly one line for the last door with no stacking and one wait task; (3) the wait line and `This route is not open yet.` never show together and the right one wins; (4) wait line for the whole cooldown with the zone bed muted, both back to normal at cooldown end. Scope: map lanes only. Mine, mine mouth, seams, colours and payout were not touched. Movement stayed closed; `FootIK.luau`, `Locomotion.luau`, `PlayerMoves.luau` parse errors are reported only and were not edited. Boofy's 13 read-only HUD files, `Pickaxe.luau`, `Tools.luau` and `PickaxeJuice.luau` were untouched. TEST ONLY, 0 Studio Play frames, no Studio writes, no save, no publish, no new HUD file or panel.

Pairs: `projects/hidden-gems/Server/TravelDoors.luau` and `projects/hidden-gems-beta/src/server/TravelDoors.luau` are byte-identical after the same pass 67 changes; `projects/hidden-gems/Client/TravelDoorsClient.luau` and `projects/hidden-gems-beta/src/client/TravelDoorsClient.luau` are also byte-identical. There is no origin BETA-only mine block difference in these edits. `projects/hidden-gems/src/client/ZoneSoundscape.luau` is map-only with no BETA copy and was not edited.

Checks:
- Failing first: `fail-first.log` -> `Ran 20 tests in 0.004s FAILED (failures=20)`; all 20 tests failed before source fixes, proof logs and doc.
- Focused pass 67: `focused.log` -> `Ran 20 tests in 0.003s OK`.
- Combined real proof `real-proof.log` combines `server.log`, `client.log` and `zone.log`; scripts `pass67_server.luau`, `pass67_client.luau` and `pass67_zone_mute.luau` load the real modules.
- Target 1 markers: `CARD_OPEN_AT_END=1`, `CARD_END_NOTE_EMPTY=1`, `CARD_END_NO_WAIT1=1`, `CARD_CLOSE_NO_STALE=1`, `CARD_CLOSE_LINE_NIL=1`, `NEXT_PRESS_WORKS=1`, `NEXT_PRESS_LINE_CORRECT=1`, `PASS67 CARD END PROOF OK`.
- Target 2 (already correct, no source edit) markers: `ABA_DOOR_A_FIRST=1`, `ABA_DOOR_B_SECOND=1`, `ABA_DOOR_A_LAST=1`, `ABA_NOTE_DOOR=A`, `ABA_ONE_TASK=1`, `ABA_SINGLE_LINE=1`, `ABA_NO_STACK=1`, `ABA_REPLACED_CLIENT=1`, `PASS67 TWO DOOR ABA PROOF OK`.
- Target 3 markers: `FAILWAIT_WAIT_FIRST=1`, `FAILWAIT_FAILED_WINS=1`, `FAILWAIT_WAIT_GONE=1`, `FAILWAIT_ONE_LINE=1`, `FAILWAIT_NEVER_BOTH=1`, `FAILWAIT_PASS_CLEARS=1`, `FAILWAIT_NEXT_WAIT_OK=1`, `PASS67 FAILED VS WAIT PROOF OK`.
- Target 4 markers: `MUTE_STATE_ASKED_WHOLE=1`, `MUTE_WHOLE_WAIT=1`, `MUTE_LINE_FULL_SEQUENCE=1`, `MUTE_BED_STOPPED=1`, `MUTE_BED_VOLUME_ZERO=1`, `MUTE_END_LINE_CLEARED=1`, `MUTE_END_STATE_IDLE=1`, `MUTE_BED_RESTORED=1`, `MUTE_BED_PLAYING_AGAIN=1`, `MUTE_BED_VOLUME_RESTORED=1`, `PASS67 MUTE WAIT PROOF OK`.
- Combined marker `PASS67 REAL PROOF OK`, plus `NO_NEW_HUD_FILE=1`, `PROTECTED_UNTOUCHED=1`, `TEST_ONLY=1`.
- Luau parse check on edited TravelDoors and client files: `luau-parse.log` has 0 SyntaxError lines (unknown Roblox globals only). Existing outside-lane parse faults reported not edited.
- Proof rounds `round-01` to `round-20` each hold `report.md`, `evidence.json` and `checks.log`; 20 `map pass 67` TEST ONLY ledger rows; doc `docs/MAP-AUDIT-PASS67.md`.
- Real Studio Play proof on TahaLaptop is owed: 0 Studio Play frames in this cloud chat.

- Final fresh origin merge `ecb67e624` (card 74, card 75 and NPC 64) kept both sides; final count mirror 10978 (origin 10958 + 20); merged checks: pass 67 focused 20 OK; map suite 2081 OK (skipped=825); card 74 20 OK; card 75 20 OK; NPC 64 20 OK; pass 57-66 focused 20 OK each; logs `merged-*.log`.

- Second fresh origin merge `38d015933` (card 76 and pickaxe feel 110) kept both sides in `24711ab72`; final count mirror 11018 (origin 10998 + 20); second merged checks: pass 67 focused 20 OK; map suite 2081 OK (skipped=825); card 76 20 OK; pickaxe 110 20 OK; logs `merged2-*.log`.
