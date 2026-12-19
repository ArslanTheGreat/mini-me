# NPC audit pass 10 round 05 - People.nearWalker skips corrupt other-walker roots

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** nearWalker did subtraction on other.root.Position without checking that the other walker root is a live BasePart with finite position.
- **Fix:** require a BasePart root and finite X/Y/Z before comparing the two walkers.
- **Proof method:** `scripts/test/test_npc_pass10_round05.py` failed on the pre-fix tree and passed after the fix. Changed BETA NPC source was synced to its projects/hidden-gems map copy (Guidance keeps its map-specific branches with the same fixes). This is code/test proof, not Play proof.
- **Fix commit:** `d4cd4d4f`
- **Test:** `scripts/test/test_npc_pass10_round05.py`
- **Before fix:** exit 1 (source assertions failed)
- **After fix:** exit 0 (pass; headless behaviour also runs when a Luau binary is present)
