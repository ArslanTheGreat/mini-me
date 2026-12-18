# NPC audit pass 10 round 13 - TalkBox.say caps scanned input lines

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** TalkBox.say looped over every entry in a supplied lines table even after enough bad entries.
- **Fix:** add MAX_SCAN 60 and scan at most min(#lines, MAX_SCAN) entries.
- **Proof method:** `scripts/test/test_npc_pass10_round13.py` failed on the pre-fix tree and passed after the fix. Changed BETA NPC source was synced to its projects/hidden-gems map copy (Guidance keeps its map-specific branches with the same fixes). This is code/test proof, not Play proof.
- **Fix commit:** `84511e20`
- **Test:** `scripts/test/test_npc_pass10_round13.py`
- **Before fix:** exit 1 (source assertions failed)
- **After fix:** exit 0 (pass; headless behaviour also runs when a Luau binary is present)
