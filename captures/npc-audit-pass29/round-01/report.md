# NPC audit pass 29 round 01 - TalkBox build guards talk screen creation inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** TalkBox.build created and styled the ScreenGui raw, so a failed screen build could error the talk box build.
- **Fix:** TalkBox.build wraps ScreenGui creation, name and style inside pcall and clears screen on failure.
- **Proof method:** `scripts/test/test_npc_pass29_round01.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass29_round01.py` (fix commit `6cce3f1a6`)
- **Before fix:** exit 1 (`FAIL: test_round01_guard (scripts.test.test_npc_pass29_round01.NpcPass29Round01.test_round01_guard)`)
- **After fix:** exit 0 (Ran 1 test OK; see `captures/npc-audit-pass29/focused-pass29.log`)
- **Regression:** all NPC tests passed (`Ran 592 tests OK (skipped=172)` on this VM)

BEFORE FIX:
FAIL: test_round01_guard (scripts.test.test_npc_pass29_round01.NpcPass29Round01.test_round01_guard)

AFTER FIX:
OK (Ran 1 test; full focused run Ran 20 tests OK)
