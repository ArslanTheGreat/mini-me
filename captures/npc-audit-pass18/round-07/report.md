# NPC audit pass 18 round 07 - People.walkLoop guards the descendant BasePart IsA check inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** People.walkLoop called d:IsA raw on every descendant, so a malformed entry errored the walker setup.
- **Fix:** Call d:IsA inside pcall and clear CanCollide only on a validated BasePart descendant.
- **Proof method:** `scripts/test/test_npc_pass18_round07.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix (Guidance keeps its map branches). This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass18_round07.py`
- **Before fix:** exit 1
- **After fix:** exit 0 (Ran 1 test OK)
