# NPC audit pass 27 round 11 - People.faceOn guards SurfaceGui creation, name and attachment inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** People.faceOn created, named and attached the face SurfaceGui raw, so a failed face build could error people placement.
- **Fix:** People.faceOn wraps SurfaceGui creation, name, face, canvas and attachment inside pcall.
- **Proof method:** `scripts/test/test_npc_pass27_round11.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass27_round11.py` (fix commit `9df0e76be`)
- **Before fix:** exit 1
- **After fix:** exit 0 (Ran 1 test OK)
- **Regression:** all NPC tests up to this round passed (`OK (skipped=12)`)
