# NPC audit pass 11 round 20 - DeepWell.addDust validates the balance returned by Wallet.add

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** DeepWell.addDust assigned p.dust = balance whenever the Wallet.add pcall succeeded, so a non-number or non-finite return value corrupted the profile dust and saved state.
- **Fix:** require balance to be a finite number before assigning p.dust, otherwise return the previous p.dust.
- **Proof method:** `scripts/test/test_npc_pass11_round20.py` failed on the pre-fix tree and passed after the fix. Changed BETA NPC source was synced to its projects/hidden-gems map copy. This is code/test proof, not Play proof.
- **Fix commit:** `8a776a4d`
- **Test:** `scripts/test/test_npc_pass11_round20.py`
- **Before fix:** exit 1 (source assertion failed)
- **After fix:** exit 0 (pass; headless behaviour also runs when a Luau binary is present)
