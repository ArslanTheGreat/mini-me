# Pickaxe Feel Pass 110 - lane close-out (TEST ONLY)

Base `26646afc4` on `main`. This is a lane close-out with no new behaviour. No lane source edits: local `PickaxeCarry.luau` and `PickaxeJuiceClient.luau` keep pass 109 hashes `8c60774110486de2` and `5d12a3da7253bdc5`, and map copies are byte-identical. Protected `Pickaxe.luau`, `Tools.luau`, `PickaxeJuice.luau`, `MineLifeClient.luau`, `Save.luau`, `Config.luau`, `PhysicalMining.luau`, `PickaxeLadder.luau`, `PickaxeTiers.luau`, ride, movement, mine and origin files are unedited. Boofy HUD files untouched. Curve option A, B or C stays Arslan's; no ladder value changed. TEST ONLY: 0 Studio Play frames, no Studio writes, no save, no publish. R6 only, C0 only.

## Target 1 - one scripted session

`captures/pickaxe-feel-pass110/session.py` is one scripted session run once, in order, each step confirmed before the next. It is a source-grounded model of one player session on base `26646afc4`, not a Studio Play recording, and it writes no game save. One run log: `captures/pickaxe-feel-pass110/logs/session.txt`.

- Target 1 step 1: join with wood. Fresh save holds wood; ladder wood gap 0.900 and price 0; carry attaches wood; join reset clears swing state. CONFIRMED.
- Target 1 step 2: swing three times. Stages 1, 2, 3 are straight down, left diagonal, right diagonal from `PickaxeClip` pattern names and `PATTERN_NEXT = { 2, 3, 1 }`; one click makes one swing and one arc; contact frame 7. CONFIRMED.
- Target 1 step 3: swap to stone and swing once. Ladder stone gap 0.874, price 250; swap clears swing timing and pattern; one stone swing lands at stage 1 with the stone gap 0.874; save carries stone. CONFIRMED.
- Target 1 step 4: drop and pick the pickaxe back up. Drop clears carry state, pattern and watchers; pickup attaches clean at stage 1 with no ghost swing. CONFIRMED.
- Target 1 step 5: teleport with it stowed. Stow stays on, tier stays stone, no swing starts and swing reset clears look. CONFIRMED.
- Target 1 step 6: die and respawn. Death clears carry state and swing; respawn resets and the first click lands one swing at stage 1 with one arc. CONFIRMED.
- Target 1 step 7: rejoin with same save. Same save stays unchanged with stone; join binds stone; first click lands one swing at stage 1 with one arc; ready lines print once per session only (4 ready lines total). CONFIRMED.

Log result: `ONE SCRIPTED SESSION COMPLETE: 7/7 steps confirmed in order, one run, not separate tests`, `session_swings=6 session_arcs=6 ready_lines=4`.

## Target 2 - full pickaxe suite twice

Full pickaxe suite (`test_pickaxe*.py`) ran twice in a row. Logs: `captures/pickaxe-feel-pass110/logs/run1.txt`, `run2.txt`, `compare.txt`.

- Run 1: `Ran 2521 tests`, `FAILED (failures=195, errors=56, skipped=227)`, 251 failing test names.
- Run 2: `Ran 2521 tests`, `FAILED (failures=195, errors=56, skipped=227)`, 251 failing test names.
- Compare: `identical=True`, `flaky_test=none`. Run one and run two have the same pass count, same skips, no flaky test and the exact same 251 failing test names: same pass count, same skips, no flaky test. No flaky test found; no fix needed. The 195 failures and 56 errors are the same known baseline as pass 109, 0 new. Pass 95-98 hold 20 outside-lane PhysicalMining parity failures.

## Target 3 - BETA and map copies

Every Pickaxe BETA/map pair checked byte for byte with SHA-256. Editable lane pairs are byte-identical; shared lane Juice is byte-identical.

| pair | BETA hash | map hash | result |
| --- | --- | --- | --- |
| client/PickaxeCarry.luau | 8c60774110486de2 | 8c60774110486de2 | identical (lane) |
| client/PickaxeClient.luau | 1ed301500df4f234 | 1ed301500df4f234 | identical |
| client/PickaxeJuiceClient.luau | 5d12a3da7253bdc5 | 5d12a3da7253bdc5 | identical (lane) |
| shared/Pickaxe.luau | 153f021c0278137f | 153f021c0278137f | identical |
| shared/PickaxeClip.luau | 72257a13c16fad17 | 72257a13c16fad17 | identical |
| shared/PickaxeHit.luau | a8de71ce8661ee70 | a8de71ce8661ee70 | identical |
| shared/PickaxeIK.luau | b1a101d6376dad3c | b1a101d6376dad3c | identical |
| shared/PickaxeJuice.luau | 3a55f902fdc2262a | 3a55f902fdc2262a | identical (lane) |
| shared/PickaxeLadder.luau | 40f6dc5cebfc7a54 | f99243b3dab55ef7 | protected mismatch (Pass 98 Part A, report only) |
| shared/PickaxeMotorChain.luau | 6ebecd9092d64bb4 | 6ebecd9092d64bb4 | identical |
| shared/PickaxeSwing.luau | 24ee032b46579572 | 14e305e21be92fcf | protected mismatch (Pass 98 Part A, report only) |
| shared/PickaxeTiers.luau | cc0d7efb6312cd9f | d0a609f07e0be975 | protected mismatch (Pass 98 Part A, report only) |

List complete: 12 pairs; 9 identical; 3 protected mismatches (PickaxeLadder, PickaxeSwing, PickaxeTiers) left as Pass 98 Part A, report only. No protected file edited.

## Target 4 - Arslan summary

## Arslan summary: passes 75 to 109 in one look

This is a lane close-out with no new behaviour, 0 Studio Play frames, R6 only, C0 only.

### What changed for a player
- The pickaxe rests on the shoulder and carry motion blends cleanly with idle, walk, run, jump and land. It stows cleanly on teleport, seat and ride, and never keeps a stuck pose after a swap, drop, death, respawn or rejoin.
- One click makes one swing and one arc, with the three-swing rhythm down, left, right. The rhythm resets clean on pause, respawn, tier swap, drop, pickup and rejoin.
- All eight tiers look, sound and feel distinct. Better tiers swing sooner, from 0.900 seconds at wood to 0.703 seconds at uranium, and a tier swap clears the old arc and sound and uses the new tier at once.
- Phone layout now scales hit numbers, arcs, bars and flashes. Mouse and touch share the same drag guard, focus loss clears cleanly, two fingers keep drag lock, and opening a panel clears hit numbers.
- Hit look is stronger and clearer: hit numbers, cracks, rings, dust, rare core banner, pooled hit sounds and a heavier top-tier tone and bigger visual arc. Hit reach stays 13 studs, so 13.2 studs never lands.
- Juice per-hit diagnostic lines are silent; ready lines print once per session; genuine faults still print every time, even after the ready line and twice in one second. A non-pickaxe tool or lantern carries nothing, shows no arc, plays no pickaxe sound and moves no pickaxe head. Rapid equip swaps, thirty tier swaps, and leaving mid-swing all clean up with no leaks, and the next rejoin swings once on the first click.
- Normal player words such as Ready? and Get ready still show in full; only pass markers and ready marker text are hidden from HUD, cards and prompts.

### Open decisions on Arslan's side
- Curve option A, B or C for tier prices and swing gaps. No ladder value was changed; all three options stay on the table.
- Protected faults that stay report only: per-swing fight lines in Output, the missing-mesh build line, and owner calls in protected files.
- Pass 98 Part A sync: map copies of PickaxeLadder, PickaxeSwing and PickaxeTiers differ from BETA. Owner and Boofy decide.
- MineLifeClient calls: mouse press repeat, touch-only drag cancel in finishPress, and no reset listener. Protected file, report only.
- Grip: the in-hand grip on the Y-long mesh uses size.X in protected Pickaxe.luau for all eight tiers. Owner decision.

### Studio checks owed
- On TahaLaptop and the owner's phone, R6 only, C0 only: carry and swing on all eight tiers, phone layout, swap, drop, pickup, teleport, death, respawn and rejoin.
- Two players at the same seam at the same moment: one break and one core between them.
- Lantern in hand: no arc, no pickaxe sound, no pickaxe head movement, lantern still works.
- 30 tier swaps in 10 seconds, leave mid-swing then rejoin first click.
- Ready? and Get ready lines show; repeated fault prints after ready; no marker or ready text in any HUD, card or prompt.

## Close-out (2026-12-19 19:54 CST (Saturday))

Close-out commit `75a462cfc`. Lane close-out, no new behaviour, no lane source edits. TEST ONLY, 0 Studio Play frames, no Studio writes, no save, no publish.

### Checks
- Fail-first before doc and session proof existed: `Ran 20 tests in 0.003s FAILED (failures=20)`.
- After proof: `Ran 20 tests in 0.028s OK`.
- Focused pickaxe: `Ran 2521 tests in 3.644s FAILED (failures=195, errors=56, skipped=227)`; 2501 baseline tests + 20 pass 110 close-out tests, same 251 failing names as pass 109, 0 new.
- Twice-run comparison: run 1 and run 2 both `Ran 2521 tests FAILED (failures=195, errors=56, skipped=227)`, 251 failing names equal, `identical=True`, `flaky_test=none`.
- Pass 95/96/97/98 set: `Ran 80 tests in 0.230s FAILED (failures=20)`; all 20 are outside-lane PhysicalMining parity failures.
- Parser test: `Ran 3 tests in 0.001s OK (skipped=3)` (no Luau parser binary).
- Full count mirror: `10895` tests (10875 at base `26646afc4` + 20 pass 110).

### Proof (`captures/pickaxe-feel-pass110/`)
20 source SVG mockups with `frame.svg` and `note.md` each under `frames/`, `NOTES.md`, `LOOK-CHECK.md`, `ARSLAN-SUMMARY.md`, `session.py`, `logs/` (session, fail-first, tests, run1, run2, compare, focused-pickaxe, pass95-98, parser), `fix.patch` (no lane source changes). Source mockups, not live Studio Play. TEST ONLY, 0 Studio Play frames, no save, no publish.

### Studio checks for pass 110 (owed on TahaLaptop and the owner's phone)
1. Join wood, three swings down, left, right; swap stone, one swing.
2. Drop, pickup, teleport stowed, die and respawn, rejoin same save.
3. All eight tiers and phone layout; lantern silent; two players at one seam.
4. 30 tier swaps, leave mid-swing, Ready? and Get ready show, faults print after ready, no markers. R6 only, C0 only.

### Fresh origin merge

Merged fresh origin main `ecb67e624` (18 commits: card audit pass 75, NPC audit pass 64, map audit pass 66 and card pass 74/75) keeping both sides. No pickaxe lane or protected file changed by the merge; conflicts resolved as union in board, handoff, where-we-are, current-state and progress feed, duplicate identical progress checks removed, README and count mirror regenerated to 10895 tests. All pass 110 checks rerun after merge.
