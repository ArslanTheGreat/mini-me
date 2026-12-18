# NPC audit pass 29 round 03 - TalkBox build guards CloseButton.make inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** TalkBox.build called CloseButton.make(box) and wrote close.ZIndex raw, so a failed close-button build could error the talk box build.
- **Fix:** TalkBox.build wraps CloseButton.make and the close ZIndex write inside pcall and clears close on failure.
- **Proof method:** `scripts/test/test_npc_pass29_round03.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass29_round03.py` (fix commit `6cce3f1a6`)
- **Before fix:** exit 1 (`FAIL: test_round03_guard (scripts.test.test_npc_pass29_round03.NpcPass29Round03.test_round03_guard)`)
- **After fix:** exit 0 (Ran 1 test OK; see `captures/npc-audit-pass29/focused-pass29.log`)
- **Regression:** all NPC tests passed (`Ran 592 tests OK (skipped=172)` on this VM)

BEFORE FIX:
FAIL: test_round03_guard (scripts.test.test_npc_pass29_round03.NpcPass29Round03.test_round03_guard)

AFTER FIX:
OK (Ran 1 test; full focused run Ran 20 tests OK)
