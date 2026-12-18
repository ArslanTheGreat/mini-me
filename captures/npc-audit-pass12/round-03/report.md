# NPC audit pass 12 round 03 - People.animateIdle checks head-look local point before atan2

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** animateIdle fed the VectorToObjectSpace result straight to atan2, so a missing or non-finite local point wrote a NaN head yaw.
- **Fix:** checks localPoint and finite localPoint.X and localPoint.Z before the clamp and atan2.
- **Proof method:** `scripts/test/test_npc_pass12_round03.py` failed on the pre-fix tree and passed after the fix. Changed BETA NPC source was synced to its projects/hidden-gems map copy (Guidance keeps its map-specific branches with the same fixes). This is code/test proof, not Play proof.
- **Fix commit:** `a125e65b`
- **Test:** `scripts/test/test_npc_pass12_round03.py`
- **Before fix:** exit 1 (source assertion failed)
- **After fix:** exit 0 (pass; headless behaviour also runs when a Luau binary is present)
