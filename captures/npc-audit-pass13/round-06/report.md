# NPC audit pass 13 round 06 - NpcTalk Triggered wraps both FireClient sends in pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** NpcTalk Triggered called remote:FireClient without pcall, so a destroyed or replaced remote errored the talk handler in both branches.
- **Fix:** Wrap both remote:FireClient calls in pcall so a stale remote cannot error the handler.
- **Proof method:** `scripts/test/test_npc_pass13_round06.py` failed on the pre-fix tree and passed after the fix. Changed BETA NPC source was synced to its projects/hidden-gems map copy (Guidance keeps its map-specific branches with the same fixes). This is code/test proof, not Play proof.
- **Fix commit:** `994edb35`
- **Test:** `scripts/test/test_npc_pass13_round06.py`
- **Before fix:** exit 1 (20 of 20 pass 13 tests failed on old source)
- **After fix:** exit 0 (pass; headless behaviour also runs when a Luau binary is present)
