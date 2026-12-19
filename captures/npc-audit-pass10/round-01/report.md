# NPC audit pass 10 round 01 - People.build validates every colour channel

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** People.build validColour checked only the red channel, so a finite red with a NaN green or blue passed into HumanoidDescription.
- **Fix:** read R, G and B and require all three to be finite before using the colour.
- **Proof method:** `scripts/test/test_npc_pass10_round01.py` failed on the pre-fix tree and passed after the fix. Changed BETA NPC source was synced to its projects/hidden-gems map copy (Guidance keeps its map-specific branches with the same fixes). This is code/test proof, not Play proof.
- **Fix commit:** `70cdadbd`
- **Test:** `scripts/test/test_npc_pass10_round01.py`
- **Before fix:** exit 1 (source assertions failed)
- **After fix:** exit 0 (pass; headless behaviour also runs when a Luau binary is present)
