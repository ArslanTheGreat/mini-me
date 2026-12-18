# NPC audit pass 17 round 01 - People.build guards the descendant BasePart IsA check inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** People.build called d:IsA on every descendant raw, so a malformed descendant errored the build.
- **Fix:** Call d:IsA inside pcall and accept only a BasePart entry before clearing CanQuery and CanTouch.
- **Proof method:** `scripts/test/test_npc_pass17_round01.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix (Guidance keeps its map branches). This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass17_round01.py`
- **Before fix:** exit 1 (FAILED failures=1)
- **After fix:** exit 0 (Ran 1 test OK)
