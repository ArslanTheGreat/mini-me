# NPC audit pass 10 round 20 - TownFolk.start validates look coordinates

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** TownFolk.start passed cfg.look.X and cfg.look.Z straight to CFrame.lookAt without checking them, so a bad look row could face a NaN target.
- **Fix:** require finite look X and Z and fall back to x - 1, z.
- **Proof method:** `scripts/test/test_npc_pass10_round20.py` failed on the pre-fix tree and passed after the fix. Changed BETA NPC source was synced to its projects/hidden-gems map copy (Guidance keeps its map-specific branches with the same fixes). This is code/test proof, not Play proof.
- **Fix commit:** `92b7ad88`
- **Test:** `scripts/test/test_npc_pass10_round20.py`
- **Before fix:** exit 1 (source assertions failed)
- **After fix:** exit 0 (pass; headless behaviour also runs when a Luau binary is present)
