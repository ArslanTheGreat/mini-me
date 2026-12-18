# NPC audit pass 11 round 05 - People.walkLoop rejects non-finite waypoint segment lengths

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** People.walkLoop compared (second - first).Magnitude and (b - a).Magnitude with MIN_SEGMENT without checking finite, so overflowing finite coordinates produced an infinite segment distance that passed the guard.
- **Fix:** store each segment magnitude and reject it when not finite before the MIN_SEGMENT comparison.
- **Proof method:** `scripts/test/test_npc_pass11_round05.py` failed on the pre-fix tree and passed after the fix. Changed BETA NPC source was synced to its projects/hidden-gems map copy. This is code/test proof, not Play proof.
- **Fix commit:** `dcb0f1f5`
- **Test:** `scripts/test/test_npc_pass11_round05.py`
- **Before fix:** exit 1 (source assertion failed)
- **After fix:** exit 0 (pass; headless behaviour also runs when a Luau binary is present)
