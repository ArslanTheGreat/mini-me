# NPC audit pass 13 round 19 - Guidance.boardPad rejects a pad Z that overflows

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** Guidance.boardPad computed bpos.Z + 4.4 without an overflow check, so a huge finite bpos.Z could send the pad Position to infinity.
- **Fix:** Compute padZ = bpos.Z + 4.4 and return nil when padZ is not finite before placing the pad.
- **Proof method:** `scripts/test/test_npc_pass13_round19.py` failed on the pre-fix tree and passed after the fix. Changed BETA NPC source was synced to its projects/hidden-gems map copy (Guidance keeps its map-specific branches with the same fixes). This is code/test proof, not Play proof.
- **Fix commit:** `994edb35`
- **Test:** `scripts/test/test_npc_pass13_round19.py`
- **Before fix:** exit 1 (20 of 20 pass 13 tests failed on old source)
- **After fix:** exit 0 (pass; headless behaviour also runs when a Luau binary is present)
