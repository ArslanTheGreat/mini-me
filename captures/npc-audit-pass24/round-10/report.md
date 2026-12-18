# NPC audit pass 24 round 10 - People.walkLoop guards the root Anchored write inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** People.walkLoop wrote root.Anchored raw, so a failed anchor release could error walker setup before the entry was stored.
- **Fix:** People.walkLoop wraps the root Anchored release inside pcall.
- **Proof method:** `scripts/test/test_npc_pass24_round10.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass24_round10.py` (fix commit `146f662eb`)
- **Before fix:** exit 1
- **After fix:** exit 0 (Ran 1 test OK)
- **Regression:** all NPC tests up to this round passed (`OK (skipped=12)`)
