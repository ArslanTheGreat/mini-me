# NPC audit pass 34 round 07 - TownFolk.cacheDoors guards door insert inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** TownFolk.cacheDoors inserted a found door raw, so an insert error could error the door scan.
- **Fix:** TownFolk.cacheDoors wraps the door table insert inside pcall.
- **Proof method:** `scripts/test/test_npc_pass34_round07.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass34_round07.py` (fix commit `d91df526d`)
- **Before fix:** exit 1 (`FAIL: test_round07_guard (scripts.test.test_npc_pass34_round07.NpcPass34Round07.test_round07_guard)`)
- **After fix:** exit 0 (Ran 1 test OK; see `captures/npc-audit-pass34/focused-pass34.log`)
- **Regression:** all NPC tests passed (`Ran 692 tests OK (skipped=172)` on this VM)

BEFORE FIX:
FAIL: test_round07_guard (scripts.test.test_npc_pass34_round07.NpcPass34Round07.test_round07_guard)

AFTER FIX:
OK (Ran 1 test; full focused run Ran 20 tests OK)
