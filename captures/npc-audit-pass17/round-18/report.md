# NPC audit pass 17 round 18 - DeepWell.pulse guards the ring stone IsA check inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** DeepWell.pulse called child:IsA raw on every portal child, so a malformed entry errored the pulse.
- **Fix:** Call child:IsA inside pcall and add only a validated BasePart ring stone.
- **Proof method:** `scripts/test/test_npc_pass17_round18.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix (Guidance keeps its map branches). This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass17_round18.py`
- **Before fix:** exit 1 (FAILED failures=1)
- **After fix:** exit 0 (Ran 1 test OK)
