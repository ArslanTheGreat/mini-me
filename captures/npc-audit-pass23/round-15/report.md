# NPC audit pass 23 round 15 - People.animateIdle guards the idle root Parent read inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** People.animateIdle read entry.root.Parent raw, so a failed Parent read could error the heartbeat for a stander.
- **Fix:** People.animateIdle wraps the idle root Parent read inside pcall.
- **Proof method:** `scripts/test/test_npc_pass23_round15.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass23_round15.py` (fix commit `99e83f365`)
- **Before fix:** exit 1
- **After fix:** exit 0 (Ran 1 test OK)
- **Regression:** all NPC tests up to this round passed (`OK (skipped=12)`)
