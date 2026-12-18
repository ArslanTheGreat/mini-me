# NPC audit pass 30 round 09 - People.faceOn guards each eye frame and corner creation and attachment inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** People.faceOn created, named, sized and attached each eye frame and its corner raw, so one failed eye build could error the whole face.
- **Fix:** People.faceOn wraps each eye frame and corner creation and attachment inside pcall.
- **Proof method:** `scripts/test/test_npc_pass30_round09.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass30_round09.py` (fix commit `ec4db2531`)
- **Before fix:** exit 1
- **After fix:** exit 0 (Ran 1 test OK)
- **Regression:** all NPC tests up to this round passed (`OK (skipped=172)`)
