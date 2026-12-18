# NPC audit pass 12 round 11 - TalkBox.viewport reads ViewportSize X and Y inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** TalkBox.viewport read size.X and size.Y from any ViewportSize value, so a malformed camera size errored the box layout.
- **Fix:** read size.X and size.Y inside pcall and fall back to 1280 x 720 when unreadable.
- **Proof method:** `scripts/test/test_npc_pass12_round11.py` failed on the pre-fix tree and passed after the fix. Changed BETA NPC source was synced to its projects/hidden-gems map copy (Guidance keeps its map-specific branches with the same fixes). This is code/test proof, not Play proof.
- **Fix commit:** `b3ef3647`
- **Test:** `scripts/test/test_npc_pass12_round11.py`
- **Before fix:** exit 1 (source assertion failed)
- **After fix:** exit 0 (pass; headless behaviour also runs when a Luau binary is present)
