# NPC audit pass 11 round 18 - Guidance.blankState clamps negative starting Shards

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** Guidance.blankState accepted a finite negative starting Shards value, so the next real Shards balance made earned count more than the player actually gained.
- **Fix:** clamp startDust below zero to 0 before building the state.
- **Proof method:** `scripts/test/test_npc_pass11_round18.py` failed on the pre-fix tree and passed after the fix. Changed BETA NPC source was synced to its projects/hidden-gems map copy. This is code/test proof, not Play proof.
- **Fix commit:** `8a776a4d`
- **Test:** `scripts/test/test_npc_pass11_round18.py`
- **Before fix:** exit 1 (source assertion failed)
- **After fix:** exit 0 (pass; headless behaviour also runs when a Luau binary is present)
