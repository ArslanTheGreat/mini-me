# NPC audit pass 11 round 02 - People.stand validates the home CFrame

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** People.stand stored any home value on the entry, so a number or table without LookVector passed to turnBody and errored when it read entry.home.LookVector.
- **Fix:** read home.LookVector inside pcall and store safeHome only when X and Z are finite and non-zero; otherwise store nil.
- **Proof method:** `scripts/test/test_npc_pass11_round02.py` failed on the pre-fix tree and passed after the fix. Changed BETA NPC source was synced to its projects/hidden-gems map copy. This is code/test proof, not Play proof.
- **Fix commit:** `dcb0f1f5`
- **Test:** `scripts/test/test_npc_pass11_round02.py`
- **Before fix:** exit 1 (source assertion failed)
- **After fix:** exit 0 (pass; headless behaviour also runs when a Luau binary is present)
