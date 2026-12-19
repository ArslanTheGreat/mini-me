# NPC audit pass 18 round 08 - People.animateIdle guards the root VectorToObjectSpace call inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** People.animateIdle called entry.root.CFrame:VectorToObjectSpace raw, so a malformed root CFrame errored the idle loop.
- **Fix:** Call VectorToObjectSpace inside pcall and keep the idle scan yaw when the call fails.
- **Proof method:** `scripts/test/test_npc_pass18_round08.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix (Guidance keeps its map branches). This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass18_round08.py`
- **Before fix:** exit 1
- **After fix:** exit 0 (Ran 1 test OK)
