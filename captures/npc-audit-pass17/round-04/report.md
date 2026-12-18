# NPC audit pass 17 round 04 - People.stand guards the descendant BasePart IsA check inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** People.stand called d:IsA on every descendant raw, so a malformed descendant errored stand.
- **Fix:** Call d:IsA inside pcall and clear CanCollide only on a BasePart descendant.
- **Proof method:** `scripts/test/test_npc_pass17_round04.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix (Guidance keeps its map branches). This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass17_round04.py`
- **Before fix:** exit 1 (FAILED failures=1)
- **After fix:** exit 0 (Ran 1 test OK)
