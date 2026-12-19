# NPC audit pass 13 round 04 - People.blinkEyes requires finite eye width and height

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** People.blinkEyes passed eye.width and eye.height straight to UDim2.fromScale, so a corrupt tracked eye entry wrote a NaN Size.
- **Fix:** Use finite eye.width and eye.height with 0.1 x 0.14 fallbacks before writing Size.
- **Proof method:** `scripts/test/test_npc_pass13_round04.py` failed on the pre-fix tree and passed after the fix. Changed BETA NPC source was synced to its projects/hidden-gems map copy (Guidance keeps its map-specific branches with the same fixes). This is code/test proof, not Play proof.
- **Fix commit:** `994edb35`
- **Test:** `scripts/test/test_npc_pass13_round04.py`
- **Before fix:** exit 1 (20 of 20 pass 13 tests failed on old source)
- **After fix:** exit 0 (pass; headless behaviour also runs when a Luau binary is present)
