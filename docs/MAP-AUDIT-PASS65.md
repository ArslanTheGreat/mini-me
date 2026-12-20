# Map audit pass 65 (TEST ONLY)

- **Claim:** Central-time `FROM: BUCK` claim heading posted before edits on `main` `5e623e594` after a fresh origin fetch (origin unchanged at `5e623e594`).
- **Fix/tests commit:** `25ebd93d1`.
- **Fresh origin merge:** origin main `32311e500` (card 73, pickaxe feel 107, NPC 62 landed) merged keeping both sides before push; final count mirror 10815 (origin 10795 + 20).
- **Status:** closed on branch after fresh origin merge `32311e500` and Central-time `FROM: BUCK` closed heading; push to main pending final fresh origin check.
- **Scope:** map lanes and report only. Mine, mine mouth, seams, colours and payout untouched. Movement stayed closed (`FootIK.luau`, `Locomotion.luau`, `PlayerMoves.luau` parse errors reported only, not edited). Boofy's 13 read-only HUD files, `Pickaxe.luau`, `Tools.luau` and `PickaxeJuice.luau` untouched. TEST ONLY, 0 Studio Play frames, no Studio writes, no save, no publish.

## Targets and result

1. **Target 1 — Cooldown wait line:** changed both `TravelDoors.luau` copies and both `TravelDoorsClient.luau` copies. The cooldown branch of `travel` now calls the existing `say` path with `string.format("Wait %d more seconds...", n)` once for a blocked press. The client listens to `BETA_TravelNote` changes and shows the note through the existing `HG_TravelLine`; no new HUD file, panel or asset. The wait line is plain and short.
2. **Target 2 — Wait line countdown:** the server starts one countdown task per cooldown, at most one update a second. The line counts down across 8 to 0 as `Wait 8 more seconds...`, `Wait 7 more seconds...`, down the sequence 8, 7, 6, 5, 4, 3, 2, 1; at the cooldown end it clears the note and stops. There is no `Wait 0` line. Repeated presses inside the same cooldown do not start a second task or send more lines, so there is no message spam. `cancelWait` stops the task on finish, death/respawn and player removal; `succeed` stops it on a real pass.
3. **Target 3 — 1.5 second arrival hold:** already correct; no source edit. Check ran: real `TravelDoors.luau` with a floor hit played the arrival cue once and set the 1.5 second hold. Several presses inside the hold caused no travel queued, no cue queued and no travel state; the first press at the hold end worked once with one travel and one cue. The source returns before `busy`/`lastTry`/`pendingPass` during the hold.
4. **Target 4 — Failed destination line:** changed both `TravelDoorsClient.luau` copies and ordered `finish` so the plain note is set before `BETA_TravelState = "refused"`. The failed line is "This route is not open yet." It shows once per failed pass, not on every press: `showLine` reuses the existing `HG_TravelLine` when the text is the same, and the client does not replace it with the pending line while a line is active. It clears when a real pass succeeds: `succeed` clears the note, the client note listener clears `HG_TravelLine`, and the test with the real client shows one failed line creation and a clear on success. The client map and BETA copies are byte-identical. TravelDoors map and BETA copies are byte-identical; no mine block difference.

## Checks

- Failing first: `captures/map-audit-pass65/fail-first.log`.
- Real headless proofs: `captures/map-audit-pass65/real-proof.log`, `wait-line-proof.log`, `arrival-hold-proof.log`, `failed-line-proof.log`.
- Proof markers: `PASS65 REAL PROOF OK`, `PASS65 WAIT LINE PROOF OK`, `PASS65 ARRIVAL HOLD PROOF OK`, `PASS65 FAILED LINE PROOF OK`, `WAIT_LINE_SOURCE=OK`, `CLIENT_NOTE_LISTENER=OK`, `NO_NEW_HUD_FILE=1`.
- Failing first: `captures/map-audit-pass65/fail-first.log` -> `Ran 20 tests in 0.006s FAILED (failures=7, errors=13)`; all 20 tests failed before proof logs and source edits.
- Focused pass 65: `focused.log` -> `Ran 20 tests in 0.002s OK`.
- Pass 64 focused 20 OK; pass 63 focused 20 OK; pass 62 focused 20 OK; pass 61 focused 20 OK; pass 60 focused 20 OK; pass 59 focused 20 OK; pass 58 focused 20 OK; pass 57 focused 20 OK.
- Map suite: `map-suite.log` -> `Ran 2041 tests in 0.878s OK (skipped=825)`, 0 failures, 0 errors.
- Luau parse check on edited TravelDoors and client files: `luau-parse.log` has 0 SyntaxError lines (unknown Roblox globals only). Existing outside-lane parse faults reported not edited.
- Count mirror: 10755 (origin 10735 + 20) before origin merge; after merging origin main `32311e500` (10795) final count mirror is 10815 (origin 10795 + 20).
- Merged checks with card 73, pickaxe 107 and NPC 62 kept: pass 65 focused 20 OK; map suite `Ran 2041 tests in 0.931s OK (skipped=825)`; card 73 focused 20 OK; pickaxe 107 focused 20 OK; NPC 62 focused 20 OK; pass 57-64 focused 20 OK each; proof ledger `TEST ONLY: 7242 rows`; `QUEUE OK`; maintainer consistent at 10815. Logs: `merge-*.log`.
- Merge compatibility: origin pass 107 added a local `print` filter in protected `PickaxeJuiceClient.luau` that drops non-ready lines. Three old map test harnesses (`test_map_pass4_round14.py`, `test_map_pass4_round18.py`, `test_map_pass6_round9.py`) now set `print = rawPrint` before appended specs so their markers print. Protected `PickaxeJuice.luau` files were not edited.
- 20 `map pass 65` TEST ONLY ledger rows; proof ledger clean; queue check `QUEUE OK`; captures `round-01..20` each hold `report.md`, `evidence.json` and `checks.log`.

- Final count mirror: 10815 (origin 10795 + 20) after origin merge `32311e500`; close commits `25ebd93d1` (fix/tests), `72b35d80a` (close-out), `34839a279` (fresh origin merge) plus this heading commit.

## Not proven

Real Studio Play proof is owed on TahaLaptop Studio: this cloud chat has 0 Play frames. Headless Luau runs use Roblox API mocks around the real modules; the client proof loads the real `TravelDoorsClient.luau`. No save, no publish. TEST ONLY.
