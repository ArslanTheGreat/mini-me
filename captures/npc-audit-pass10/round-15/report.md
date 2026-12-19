# NPC audit pass 10 round 15 - Guidance.tick ignores negative pulls

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** Guidance.tick copied any finite pulls attribute, including a negative value, into s.pulls.
- **Fix:** accept pulls only when non-negative and floor the value before storing it.
- **Proof method:** `scripts/test/test_npc_pass10_round15.py` failed on the pre-fix tree and passed after the fix. Changed BETA NPC source was synced to its projects/hidden-gems map copy (Guidance keeps its map-specific branches with the same fixes). This is code/test proof, not Play proof.
- **Fix commit:** `84511e20`
- **Test:** `scripts/test/test_npc_pass10_round15.py`
- **Before fix:** exit 1 (source assertions failed)
- **After fix:** exit 0 (pass; headless behaviour also runs when a Luau binary is present)
