# NPC audit pass 21 round 01 - NpcTalk parses cleanly and walker speed clamps to 24

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** NpcTalk had a duplicate NpcTalk.LINES = { line and People.walkLoop dropped the safeWalkSpeed clamp.
- **Fix:** Removed the duplicate NpcTalk.LINES = { line; restored safeWalkSpeed in People.walkLoop; repaired stale Luau test shims and old mocks without weakening assertions.
- **Proof method:** `scripts/test/test_npc_pass21_round01.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass21_round01.py` (fix commit `eab0cb463`)
- **Before fix:** exit 1
- **After fix:** exit 0 (Ran 1 test OK)
