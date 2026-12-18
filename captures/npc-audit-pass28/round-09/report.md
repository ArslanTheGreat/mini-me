# NPC audit pass 28 round 09 - NpcTalk isCastNpc guards GetPlayerFromCharacter inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** NpcTalk isCastNpc called Players:GetPlayerFromCharacter raw, so a failed player lookup could error cast talk setup.
- **Fix:** NpcTalk isCastNpc wraps GetPlayerFromCharacter inside pcall and rejects the cast model on failure.
- **Proof method:** `scripts/test/test_npc_pass28_round09.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass28_round09.py` (fix commit `78e58e0d1`)
- **Before fix:** exit 1 (`FAIL: test_round09_guard (scripts.test.test_npc_pass28_round09.NpcPass28Round09.test_round09_guard)`)
- **After fix:** exit 0 (Ran 1 test OK; see `captures/npc-audit-pass28/focused-pass28.log`)
- **Regression:** all NPC tests up to this round passed (`Ran 572 tests OK (skipped=172)` on this VM)

BEFORE FIX:
FAIL: test_round09_guard (scripts.test.test_npc_pass28_round09.NpcPass28Round09.test_round09_guard)

AFTER FIX:
OK (Ran 1 test; full focused run Ran 20 tests OK)
