# NPC audit pass 28 round 12 - NpcTalk start prunes stale wiredClicks detectors inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** NpcTalk.start kept destroyed ClickDetectors in wiredClicks forever, so the click table grew stale after models were removed.
- **Fix:** NpcTalk.start prunes stale wiredClicks entries with a guarded Parent read, matching the wiredPrompts prune.
- **Proof method:** `scripts/test/test_npc_pass28_round12.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass28_round12.py` (fix commit `78e58e0d1`)
- **Before fix:** exit 1 (`FAIL: test_round12_guard (scripts.test.test_npc_pass28_round12.NpcPass28Round12.test_round12_guard)`)
- **After fix:** exit 0 (Ran 1 test OK; see `captures/npc-audit-pass28/focused-pass28.log`)
- **Regression:** all NPC tests up to this round passed (`Ran 572 tests OK (skipped=172)` on this VM)

BEFORE FIX:
FAIL: test_round12_guard (scripts.test.test_npc_pass28_round12.NpcPass28Round12.test_round12_guard)

AFTER FIX:
OK (Ran 1 test; full focused run Ran 20 tests OK)
