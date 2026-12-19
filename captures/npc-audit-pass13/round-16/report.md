# NPC audit pass 13 round 16 - DeepWell.start replaces a wrong-class DeepWellControl

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** DeepWell.start reused an existing DeepWellControl object without checking it is a BindableFunction, so a wrong-class control failed on OnInvoke.
- **Fix:** Check control == nil or control:IsA("BindableFunction") inside pcall and destroy and replace a wrong-class control.
- **Proof method:** `scripts/test/test_npc_pass13_round16.py` failed on the pre-fix tree and passed after the fix. Changed BETA NPC source was synced to its projects/hidden-gems map copy (Guidance keeps its map-specific branches with the same fixes). This is code/test proof, not Play proof.
- **Fix commit:** `994edb35`
- **Test:** `scripts/test/test_npc_pass13_round16.py`
- **Before fix:** exit 1 (20 of 20 pass 13 tests failed on old source)
- **After fix:** exit 0 (pass; headless behaviour also runs when a Luau binary is present)
