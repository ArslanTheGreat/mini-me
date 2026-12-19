# NPC audit pass 10 round 14 - Guidance.wordsLeft rejects a non-finite time

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** Guidance.wordsLeft passed seconds straight to math.floor, so NaN or infinity produced a corrupt timer phrase.
- **Fix:** keep under a minute for any non-number or non-finite seconds and floor only finite numbers.
- **Proof method:** `scripts/test/test_npc_pass10_round14.py` failed on the pre-fix tree and passed after the fix. Changed BETA NPC source was synced to its projects/hidden-gems map copy (Guidance keeps its map-specific branches with the same fixes). This is code/test proof, not Play proof.
- **Fix commit:** `84511e20`
- **Test:** `scripts/test/test_npc_pass10_round14.py`
- **Before fix:** exit 1 (source assertions failed)
- **After fix:** exit 0 (pass; headless behaviour also runs when a Luau binary is present)
