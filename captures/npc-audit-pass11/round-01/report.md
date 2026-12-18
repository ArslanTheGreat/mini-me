# NPC audit pass 11 round 01 - People.animateIdle sanitizes a non-finite clock

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** People.animateIdle added any entry clock value to dt, so a NaN or infinite entry.clock stayed NaN forever and wrote NaN joint C0 angles on every heartbeat.
- **Fix:** reset a non-finite entry.clock to 0 before adding dt in animateIdle.
- **Proof method:** `scripts/test/test_npc_pass11_round01.py` failed on the pre-fix tree and passed after the fix. Changed BETA NPC source was synced to its projects/hidden-gems map copy. This is code/test proof, not Play proof.
- **Fix commit:** `da8f3dac`
- **Test:** `scripts/test/test_npc_pass11_round01.py`
- **Before fix:** exit 1 (source assertion failed)
- **After fix:** exit 0 (pass; headless behaviour also runs when a Luau binary is present)
