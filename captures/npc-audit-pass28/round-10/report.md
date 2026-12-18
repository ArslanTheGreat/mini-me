# NPC audit pass 28 round 10 - People.faceOn guards each brow frame creation, config and attachment inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** People.faceOn created, named, sized and attached each brow frame raw, so one failed brow build could error the whole face.
- **Fix:** People.faceOn wraps each brow frame creation, config and attachment inside pcall.
- **Proof method:** `scripts/test/test_npc_pass28_round10.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass28_round10.py` (fix commit `ec4db2531`)
- **Before fix:** exit 1
- **After fix:** exit 0 (Ran 1 test OK)
- **Regression:** all NPC tests up to this round passed (`OK (skipped=172)`)
