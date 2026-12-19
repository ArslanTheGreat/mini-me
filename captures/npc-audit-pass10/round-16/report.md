# NPC audit pass 10 round 16 - Guidance.tick guards the root before the dark-tier check

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** Guidance.tick read root.Position.Y without checking that root was a BasePart with finite Y.
- **Fix:** read rootY only from a BasePart with finite Position and use it for the dark-tier test.
- **Proof method:** `scripts/test/test_npc_pass10_round16.py` failed on the pre-fix tree and passed after the fix. Changed BETA NPC source was synced to its projects/hidden-gems map copy (Guidance keeps its map-specific branches with the same fixes). This is code/test proof, not Play proof.
- **Fix commit:** `84511e20`
- **Test:** `scripts/test/test_npc_pass10_round16.py`
- **Before fix:** exit 1 (source assertions failed)
- **After fix:** exit 0 (pass; headless behaviour also runs when a Luau binary is present)
