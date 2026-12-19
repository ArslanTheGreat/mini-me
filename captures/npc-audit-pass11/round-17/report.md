# NPC audit pass 11 round 17 - Guidance.coreSpot and benchSpot validate target positions

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** Guidance.coreSpot and benchSpot returned core.Position or bench.Position with no finite check, so a non-finite world part sent the quest target to NaN.
- **Fix:** read each position into a local and return it only when X, Y and Z are finite, otherwise keep the fallback spot.
- **Proof method:** `scripts/test/test_npc_pass11_round17.py` failed on the pre-fix tree and passed after the fix. Changed BETA NPC source was synced to its projects/hidden-gems map copy. This is code/test proof, not Play proof.
- **Fix commit:** `8a776a4d`
- **Test:** `scripts/test/test_npc_pass11_round17.py`
- **Before fix:** exit 1 (source assertion failed)
- **After fix:** exit 0 (pass; headless behaviour also runs when a Luau binary is present)
