# NPC audit pass 25 round 10 - People.walkLoop guards the descendant CanCollide writes inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** People.walkLoop wrote d.CanCollide raw on every body part, so a failed collision write could error walker setup before the entry was stored.
- **Fix:** People.walkLoop wraps the descendant CanCollide writes inside pcall.
- **Proof method:** `scripts/test/test_npc_pass25_round10.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass25_round10.py` (fix commit `fdc348701`)
- **Before fix:** exit 1
- **After fix:** exit 0 (Ran 1 test OK)
- **Regression:** all NPC tests up to this round passed (`OK (skipped=12)`)
