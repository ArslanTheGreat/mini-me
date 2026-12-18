# NPC audit pass 13 round 17 - DeepWell.pulse bumpLight ignores a non-finite Brightness

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** DeepWell.pulse bumpLight added to item.Brightness without a finite check, so a corrupt brightness became NaN and never restored.
- **Fix:** Return before adding when item.Brightness is not a finite number.
- **Proof method:** `scripts/test/test_npc_pass13_round17.py` failed on the pre-fix tree and passed after the fix. Changed BETA NPC source was synced to its projects/hidden-gems map copy (Guidance keeps its map-specific branches with the same fixes). This is code/test proof, not Play proof.
- **Fix commit:** `994edb35`
- **Test:** `scripts/test/test_npc_pass13_round17.py`
- **Before fix:** exit 1 (20 of 20 pass 13 tests failed on old source)
- **After fix:** exit 0 (pass; headless behaviour also runs when a Luau binary is present)
