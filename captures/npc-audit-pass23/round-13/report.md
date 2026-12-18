# NPC audit pass 23 round 13 - People.stand guards the stander root Anchored write inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** People.stand wrote root.Anchored raw, so a failing Anchored write could error standing a person and skip the idle record.
- **Fix:** People.stand wraps the stander root Anchored write inside pcall.
- **Proof method:** `scripts/test/test_npc_pass23_round13.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass23_round13.py` (fix commit `99e83f365`)
- **Before fix:** exit 1
- **After fix:** exit 0 (Ran 1 test OK)
- **Regression:** all NPC tests up to this round passed (`OK (skipped=12)`)
