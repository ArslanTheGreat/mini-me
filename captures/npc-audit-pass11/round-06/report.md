# NPC audit pass 11 round 06 - TownFolk.pathPointOk validates Y as well as X and Z

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** TownFolk.pathPointOk only read and checked point.X and point.Z, so a waypoint with a NaN Y passed the guard and pathSamples copied the NaN Y into samples.
- **Fix:** read point.X, point.Y and point.Z and require all three finite.
- **Proof method:** `scripts/test/test_npc_pass11_round06.py` failed on the pre-fix tree and passed after the fix. Changed BETA NPC source was synced to its projects/hidden-gems map copy. This is code/test proof, not Play proof.
- **Fix commit:** `8a73c776`
- **Test:** `scripts/test/test_npc_pass11_round06.py`
- **Before fix:** exit 1 (source assertion failed)
- **After fix:** exit 0 (pass; headless behaviour also runs when a Luau binary is present)
