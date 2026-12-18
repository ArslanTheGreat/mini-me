# NPC audit pass 23 round 14 - People.walkLoop guards the initial MoveTo call inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** People.walkLoop called humanoid MoveTo raw for the first waypoint, so a failed MoveTo could error the walker setup.
- **Fix:** People.walkLoop wraps the initial humanoid MoveTo call inside pcall.
- **Proof method:** `scripts/test/test_npc_pass23_round14.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass23_round14.py` (fix commit `99e83f365`)
- **Before fix:** exit 1
- **After fix:** exit 0 (Ran 1 test OK)
- **Regression:** all NPC tests up to this round passed (`OK (skipped=12)`)
