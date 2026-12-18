# NPC audit pass 14 round 12 - TalkBox.panelOpen reads AbsoluteSize.Y through a finite helper

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** TalkBox.panelOpen compared frame.AbsoluteSize.Y raw, so a malformed GUI size errored the panel check.
- **Fix:** Add tallEnough(gui) that reads gui.AbsoluteSize.Y inside pcall and requires a finite value over 200.
- **Proof method:** `scripts/test/test_npc_pass14_round12.py` failed on the pre-fix tree and passed after the fix. Changed BETA NPC source was synced to its projects/hidden-gems map copy (Guidance keeps its map-specific branches with the same fixes). This is code/test proof, not Play proof.
- **Fix commit:** `44d9d566`
- **Test:** `scripts/test/test_npc_pass14_round12.py`
- **Before fix:** exit 1 (20 of 20 pass 14 tests failed or errored on old source)
- **After fix:** exit 0 (pass; headless behaviour also runs when a Luau binary is present)
