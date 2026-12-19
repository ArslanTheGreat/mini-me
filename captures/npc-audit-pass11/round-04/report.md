# NPC audit pass 11 round 04 - People heartbeat pauses walkers at the validated anchor

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** The People Heartbeat pause and rest branches called humanoid:MoveTo(root.Position) with the raw root position even after the loop had already validated a finite anchor elsewhere.
- **Fix:** use the validated finite anchor for both pause and rest MoveTo calls.
- **Proof method:** `scripts/test/test_npc_pass11_round04.py` failed on the pre-fix tree and passed after the fix. Changed BETA NPC source was synced to its projects/hidden-gems map copy. This is code/test proof, not Play proof.
- **Fix commit:** `dcb0f1f5`
- **Test:** `scripts/test/test_npc_pass11_round04.py`
- **Before fix:** exit 1 (source assertion failed)
- **After fix:** exit 0 (pass; headless behaviour also runs when a Luau binary is present)
