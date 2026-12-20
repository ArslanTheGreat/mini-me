# Map audit pass 66 (TEST ONLY)

- **Claim:** Central-time `FROM: BUCK` claim heading posted before edits on `main` `3a9d90cf5` after a fresh origin fetch (origin unchanged at `3a9d90cf5`).
- **Fix/tests commit:** `92a5f96ae`.
- **Fresh origin merge:** origin main `647cd1e69` (pickaxe feel 108 and NPC 63 landed; card 74 was not present in this origin fetch) merged keeping both sides before push; final count mirror 10875 (origin 10855 + 20).
- **Final fresh origin merge:** origin main `26646afc4` (pickaxe feel 109 landed) merged keeping both sides before push; final count mirror 10895 (origin 10875 + 20).
- **Status:** closed on branch after second fresh origin merge `26646afc4` and Central-time `FROM: BUCK` closed heading; push to main pending final fresh origin check.
- **Scope:** map lanes and report only. Mine, mine mouth, seams, colours and payout untouched. Movement stayed closed (`FootIK.luau`, `Locomotion.luau`, `PlayerMoves.luau` parse errors reported only, not edited). Boofy's 13 read-only HUD files, `Pickaxe.luau`, `Tools.luau` and `PickaxeJuice.luau` untouched. TEST ONLY, 0 Studio Play frames, no Studio writes, no save, no publish. no new HUD file or panel; the existing `HG_TravelLine` is reused.

## Targets and result

1. **Target 1 — phone wait line at 280 px:** changed both `TravelDoorsClient.luau` copies. The existing `HG_TravelLine` label now has `TextWrapped = false`, `TextScaled = true` and `TextTruncate = Enum.TextTruncate.None`. At a 280 px screen the line is 256 px wide and 44 px tall, so `Wait 8 more seconds...` and `Wait 1 more seconds...` fit with no wrap into two lines and no clipping. Text scaling keeps the top count and 1 readable.
2. **Target 2 — wait line with the card page open:** changed both `TravelDoorsClient.luau` copies. The line watches `EdgeMenu == "CARDS"` and `HG_RevealCardOpen == true`. While the card page is open the line is hidden (`ScreenGui.Enabled = false` and label `Visible = false`), so it must not draw over the card page or sit under it. When the card page closes the line is restored with the current note, or cleared if no note remains.
3. **Target 3 — leaving the door or zone during a wait:** changed both `TravelDoors.luau` copies. Each wait records its pressed door. The countdown tick and the portal loop check the door zone; leaving the door zone or teleporting away cancels the task, clears `BETA_TravelNote` and `BETA_TravelNoteDoor`, with no stale `Wait N` left on screen and no leftover task running.
4. **Target 4 — two doors in one place:** changed both `TravelDoors.luau` copies and the client line path. `BETA_TravelNoteDoor` records the pressed door. A press on the other door replaces the wait line and retargets the one existing wait task to that door, so the line can only show for the door the player actually pressed and presses do not stack two lines or two tasks.

## Checks

- Failing first: `captures/map-audit-pass66/fail-first.log` -> `Ran 20 tests in 0.007s FAILED (errors=20)`.
- Proof logs: `captures/map-audit-pass66/real-proof.log`, `phone-fit-proof.log`, `card-page-proof.log`, `leave-zone-proof.log`, `two-door-proof.log`.
- Proof markers: `PASS66 REAL PROOF OK`, `PASS66 PHONE FIT PROOF OK`, `PASS66 CARD PAGE PROOF OK`, `PASS66 LEAVE PROOF OK`, `PASS66 TWO DOOR PROOF OK`.
- Failing first: `captures/map-audit-pass66/fail-first.log` -> `Ran 20 tests in 0.007s FAILED (errors=20)`; all 20 tests failed before proof logs and doc.
- Focused pass 66: `focused.log` -> `Ran 20 tests in 0.002s OK`.
- Pass 65 focused 20 OK; pass 64 focused 20 OK; pass 63 focused 20 OK; pass 62 focused 20 OK; pass 61 focused 20 OK; pass 60 focused 20 OK; pass 59 focused 20 OK; pass 58 focused 20 OK; pass 57 focused 20 OK.
- Map suite: `map-suite.log` -> `Ran 2061 tests in 0.923s OK (skipped=825)`, 0 failures, 0 errors. Old pin in `test_map_pass3_round15.py` refreshed for pass 66 no-wrap and scaled line.
- Luau parse check on edited TravelDoors and client files: `luau-parse.log` has 0 SyntaxError lines (unknown Roblox globals only). Existing outside-lane parse faults reported not edited.
- Count mirror: 10835 (origin 10815 + 20) before origin merge; after merging origin main `647cd1e69` (10855) final count mirror is 10875 (origin 10855 + 20).
- Merged checks: pass 66 focused 20 OK; map suite `Ran 2061 tests in 0.980s OK (skipped=825)`; pickaxe 108 focused 20 OK; NPC 63 focused 20 OK; card 74 had no tests in this origin fetch; pass 57-65 focused 20 OK each. Logs: `merge-*.log`.
- 20 `map pass 66` TEST ONLY ledger rows; proof ledger clean; queue check `QUEUE OK`; captures `round-01..20` each hold `report.md`, `evidence.json` and `checks.log`.

- Final count mirror: 10895 (origin 10875 + 20) after second origin merge `26646afc4` (origin 10855 + pickaxe 109 20 = 10875); close commits `92a5f96ae` (fix/tests), `010df97cd` (close-out), `fac47eb58` (first fresh origin merge 647cd1e69), `7d0d04dc8` (closed heading), plus this second origin merge commit. Card 74 was not present in fetched origin; pickaxe 108, NPC 63 and pickaxe 109 were kept.
- Second merged checks: pass 66 focused 20 OK; map suite `Ran 2061 tests in 0.939s OK (skipped=825)`; pickaxe 109 focused 20 OK; pickaxe 108 focused 20 OK; NPC 63 focused 20 OK. Logs `merge2-*.log`.

## Not proven

Real Studio Play proof is owed on TahaLaptop Studio: this cloud chat has 0 Play frames. Headless Luau runs use Roblox API mocks around the real modules; the client proof loads the real `TravelDoorsClient.luau`. No save, no publish. TEST ONLY.
