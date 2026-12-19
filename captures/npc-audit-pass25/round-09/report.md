# NPC audit pass 25 round 09 - People.build guards the descendant CanQuery and CanTouch writes inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** People.build wrote d.CanQuery and d.CanTouch raw on every body part, so a failed target or touch write could error the whole person build.
- **Fix:** People.build wraps the descendant CanQuery and CanTouch writes inside pcall.
- **Proof method:** `scripts/test/test_npc_pass25_round09.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass25_round09.py` (fix commit `fdc348701`)
- **Before fix:** exit 1
- **After fix:** exit 0 (Ran 1 test OK)
- **Regression:** all NPC tests up to this round passed (`OK (skipped=12)`)
