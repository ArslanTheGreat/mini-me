# NPC audit pass 24 round 09 - People.stand guards the descendant CanCollide write inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** People.stand wrote d.CanCollide raw on every body part, so a failed collision write could error the stand setup before the idle entry was stored.
- **Fix:** People.stand wraps the descendant CanCollide writes inside pcall.
- **Proof method:** `scripts/test/test_npc_pass24_round09.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass24_round09.py` (fix commit `146f662eb`)
- **Before fix:** exit 1
- **After fix:** exit 0 (Ran 1 test OK)
- **Regression:** all NPC tests up to this round passed (`OK (skipped=12)`)
