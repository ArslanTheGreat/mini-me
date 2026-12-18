# NPC audit pass 31 round 02 - TalkBox clipChars guards utf8.len inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** TalkBox.clipChars called utf8.len(raw text) raw, so a malformed text value could error clipping.
- **Fix:** TalkBox.clipChars wraps utf8.len inside pcall and returns the text unchanged when counting fails.
- **Proof method:** `scripts/test/test_npc_pass31_round02.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass31_round02.py` (fix commit `a7890987f`)
- **Before fix:** exit 1 (`FAIL: test_round02_guard (scripts.test.test_npc_pass31_round02.NpcPass31Round02.test_round02_guard)`)
- **After fix:** exit 0 (Ran 1 test OK; see `captures/npc-audit-pass31/focused-pass31.log`)
- **Regression:** all NPC tests passed (`Ran 632 tests OK (skipped=172)` on this VM)

BEFORE FIX:
FAIL: test_round02_guard (scripts.test.test_npc_pass31_round02.NpcPass31Round02.test_round02_guard)

AFTER FIX:
OK (Ran 1 test; full focused run Ran 20 tests OK)
