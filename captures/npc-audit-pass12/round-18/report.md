# NPC audit pass 12 round 18 - DeepWell.addDust no-profile branch validates the Wallet balance

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** The no-profile branch of DeepWell.addDust returned any numeric Wallet.add balance, including NaN, infinite or negative values.
- **Fix:** require the balance to be finite and non-negative before returning it, else return 0.
- **Proof method:** `scripts/test/test_npc_pass12_round18.py` failed on the pre-fix tree and passed after the fix. Changed BETA NPC source was synced to its projects/hidden-gems map copy (Guidance keeps its map-specific branches with the same fixes). This is code/test proof, not Play proof.
- **Fix commit:** `4d731a37`
- **Test:** `scripts/test/test_npc_pass12_round18.py`
- **Before fix:** exit 1 (source assertion failed)
- **After fix:** exit 0 (pass; headless behaviour also runs when a Luau binary is present)
