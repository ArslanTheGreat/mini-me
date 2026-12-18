# NPC audit pass 29 round 04 - TalkBox say guards short line call inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** TalkBox.say called short(lines[index]) raw per line, so a failed short call could error the talk box display.
- **Fix:** TalkBox.say wraps short(lines[index]) inside pcall and skips a failed line.
- **Proof method:** `scripts/test/test_npc_pass29_round04.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass29_round04.py` (fix commit `6cce3f1a6`)
- **Before fix:** exit 1 (`FAIL: test_round04_guard (scripts.test.test_npc_pass29_round04.NpcPass29Round04.test_round04_guard)`)
- **After fix:** exit 0 (Ran 1 test OK; see `captures/npc-audit-pass29/focused-pass29.log`)
- **Regression:** all NPC tests passed (`Ran 592 tests OK (skipped=172)` on this VM)

BEFORE FIX:
FAIL: test_round04_guard (scripts.test.test_npc_pass29_round04.NpcPass29Round04.test_round04_guard)

AFTER FIX:
OK (Ran 1 test; full focused run Ran 20 tests OK)
