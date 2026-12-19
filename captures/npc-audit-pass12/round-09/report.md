# NPC audit pass 12 round 09 - NpcTalk Triggered checks the stored press time before the second press

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** The Triggered handler compared now with previous.at without a type or finite check, so a corrupt stored press time could misread or error the second press.
- **Fix:** read previousAt and require a finite number before the recent second-press test.
- **Proof method:** `scripts/test/test_npc_pass12_round09.py` failed on the pre-fix tree and passed after the fix. Changed BETA NPC source was synced to its projects/hidden-gems map copy (Guidance keeps its map-specific branches with the same fixes). This is code/test proof, not Play proof.
- **Fix commit:** `aabd262c`
- **Test:** `scripts/test/test_npc_pass12_round09.py`
- **Before fix:** exit 1 (source assertion failed)
- **After fix:** exit 0 (pass; headless behaviour also runs when a Luau binary is present)
