# NPC audit pass 34 round 12 - People.build guards descendant scan inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** People.build called model:GetDescendants() raw, so a scan error could error the build after the body is made.
- **Fix:** People.build wraps the build descendant scan inside pcall and keeps the inner IsA and query guards.
- **Proof method:** `scripts/test/test_npc_pass34_round12.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass34_round12.py` (fix commit `d91df526d`)
- **Before fix:** exit 1 (`FAIL: test_round12_guard (scripts.test.test_npc_pass34_round12.NpcPass34Round12.test_round12_guard)`)
- **After fix:** exit 0 (Ran 1 test OK; see `captures/npc-audit-pass34/focused-pass34.log`)
- **Regression:** all NPC tests passed (`Ran 692 tests OK (skipped=172)` on this VM)

BEFORE FIX:
FAIL: test_round12_guard (scripts.test.test_npc_pass34_round12.NpcPass34Round12.test_round12_guard)

AFTER FIX:
OK (Ran 1 test; full focused run Ran 20 tests OK)
