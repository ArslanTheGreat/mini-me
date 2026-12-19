# NPC audit pass 37 round 11 - People.faceOn guards the mouth frame and corner creation and attachment inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** People.faceOn created, named, sized and attached the mouth frame and its corner raw, so a failed mouth build could error the whole face.
- **Fix:** People.faceOn wraps the mouth frame and corner creation and attachment inside pcall.
- **Proof method:** `scripts/test/test_npc_pass37_round11.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass37_round11.py` (fix commit `ec4db2531`)
- **Before fix:** exit 1
- **After fix:** exit 0 (Ran 1 test OK)
- **Regression:** all NPC tests up to this round passed (`OK (skipped=172)`)
