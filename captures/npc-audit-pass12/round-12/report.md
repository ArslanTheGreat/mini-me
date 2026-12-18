# NPC audit pass 12 round 12 - TalkBox.giveWalkBack ignores a non-finite saved walk speed

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** giveWalkBack restored savedWalk whenever it was truthy, so a NaN or infinite saved speed was written back to the humanoid.
- **Fix:** require savedWalk to be a finite number before writing WalkSpeed.
- **Proof method:** `scripts/test/test_npc_pass12_round12.py` failed on the pre-fix tree and passed after the fix. Changed BETA NPC source was synced to its projects/hidden-gems map copy (Guidance keeps its map-specific branches with the same fixes). This is code/test proof, not Play proof.
- **Fix commit:** `b3ef3647`
- **Test:** `scripts/test/test_npc_pass12_round12.py`
- **Before fix:** exit 1 (source assertion failed)
- **After fix:** exit 0 (pass; headless behaviour also runs when a Luau binary is present)
