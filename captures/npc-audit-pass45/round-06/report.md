# NPC audit pass 45 round 06 - TalkBox treats a disabled ScreenGui as open

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** panelOpen scanned descendants of a disabled ScreenGui and returned true from a visible tall child, closing the talk box wrongly.
- **Fix:** panelOpen checks gui.Enabled and skips the descendant scan when Enabled is false.
- **Proof method:** `scripts/test/test_npc_pass45_round06.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass45_round06.py` (fix/tests commit `cd40963a5`)
- **Before fix:** exit 1 (per-round test failed; combined baseline 20 tests, 20 failures)
- **After fix:** exit 0 (Ran 1 test OK; see `captures/npc-audit-pass45/focused-pass45.log`)
- **Regression:** all NPC tests passed (`Ran 912 tests in 1.065s OK (skipped=172)` on this VM)

BEFORE FIX:
FAIL: test_round06_fault (scripts.test.test_npc_pass45_round06.NpcPass45Round06.test_round06_fault)

AFTER FIX:
OK (Ran 1 test; full focused run Ran 20 tests OK)
