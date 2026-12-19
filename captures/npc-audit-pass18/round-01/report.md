# NPC audit pass 18 round 01 - People.build guards the head and arm part IsA checks inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** People.build called p:IsA on the Head and arm entries raw, so a malformed part errored the build.
- **Fix:** Call p:IsA inside pcall and tint the part only when the call succeeds and it is a BasePart.
- **Proof method:** `scripts/test/test_npc_pass18_round01.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix (Guidance keeps its map branches). This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass18_round01.py`
- **Before fix:** exit 1
- **After fix:** exit 0 (Ran 1 test OK)
