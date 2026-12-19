# NPC audit pass 11 round 19 - DeepWell.walletShards sanitizes a corrupt Wallet balance

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** DeepWell.walletShards returned whatever Wallet.balance returned when the pcall succeeded, so a non-number, NaN, infinite or negative balance flowed into push, state and paid pulls.
- **Fix:** return balance only when it is a finite non-negative number, otherwise return 0.
- **Proof method:** `scripts/test/test_npc_pass11_round19.py` failed on the pre-fix tree and passed after the fix. Changed BETA NPC source was synced to its projects/hidden-gems map copy. This is code/test proof, not Play proof.
- **Fix commit:** `8a776a4d`
- **Test:** `scripts/test/test_npc_pass11_round19.py`
- **Before fix:** exit 1 (source assertion failed)
- **After fix:** exit 0 (pass; headless behaviour also runs when a Luau binary is present)
