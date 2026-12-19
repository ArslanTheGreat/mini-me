# NPC audit pass 10 round 04 - People.animateWalk sanitizes clock and walkPhase

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** A non-finite entry clock or walkPhase stayed NaN forever in animateWalk.
- **Fix:** reset non-finite clock and walkPhase to 0 before advancing the clock and computing the gait.
- **Proof method:** `scripts/test/test_npc_pass10_round04.py` failed on the pre-fix tree and passed after the fix. Changed BETA NPC source was synced to its projects/hidden-gems map copy (Guidance keeps its map-specific branches with the same fixes). This is code/test proof, not Play proof.
- **Fix commit:** `d4cd4d4f`
- **Test:** `scripts/test/test_npc_pass10_round04.py`
- **Before fix:** exit 1 (source assertions failed)
- **After fix:** exit 0 (pass; headless behaviour also runs when a Luau binary is present)
