# NPC audit pass 19 round 01 - People.build guards the leg part IsA checks inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** People.build called p:IsA raw for the Left Leg and Right Leg parts, so a malformed leg errored the build.
- **Fix:** Call p:IsA inside pcall and tint the leg only when the call succeeds and it is a BasePart.
- **Proof method:** `scripts/test/test_npc_pass19_round01.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix (Guidance keeps its map branches). This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass19_round01.py`
- **Before fix:** exit 1
- **After fix:** exit 0 (Ran 1 test OK)
