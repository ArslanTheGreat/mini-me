# NPC audit pass 33 round 17 - People.stand guards descendant scan inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** People.stand called model:GetDescendants() raw, so a scan error could error stand before the entry is tracked.
- **Fix:** People.stand wraps the descendant scan in pcall while keeping each inner IsA and CanCollide guard.
- **Proof method:** `scripts/test/test_npc_pass33_round17.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass33_round17.py` (fix commit `c7025ce9c`)
- **Before fix:** exit 1 (`FAIL: test_round17_guard (scripts.test.test_npc_pass33_round17.NpcPass33Round17.test_round17_guard)`)
- **After fix:** exit 0 (Ran 1 test OK; see `captures/npc-audit-pass33/focused-pass33.log`)
- **Regression:** all NPC tests passed (`Ran 672 tests OK (skipped=172)` on this VM)

BEFORE FIX:
FAIL: test_round17_guard (scripts.test.test_npc_pass33_round17.NpcPass33Round17.test_round17_guard)

AFTER FIX:
OK (Ran 1 test; full focused run Ran 20 tests OK)
