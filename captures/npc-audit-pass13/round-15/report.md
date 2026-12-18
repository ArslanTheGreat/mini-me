# NPC audit pass 13 round 15 - DeepWell.addDust profile branch rejects a negative Wallet.add balance

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** DeepWell.addDust profile branch stored any numeric Wallet.add balance, including negative values, as the new dust total.
- **Fix:** Return p.dust when Wallet.add returns a negative balance.
- **Proof method:** `scripts/test/test_npc_pass13_round15.py` failed on the pre-fix tree and passed after the fix. Changed BETA NPC source was synced to its projects/hidden-gems map copy (Guidance keeps its map-specific branches with the same fixes). This is code/test proof, not Play proof.
- **Fix commit:** `994edb35`
- **Test:** `scripts/test/test_npc_pass13_round15.py`
- **Before fix:** exit 1 (20 of 20 pass 13 tests failed on old source)
- **After fix:** exit 0 (pass; headless behaviour also runs when a Luau binary is present)
