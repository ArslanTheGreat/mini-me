# NPC audit pass 12 round 05 - TownFolk.start rejects a zero-length look target

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** TownFolk.start passed a look target equal to the spot straight to CFrame.lookAt, which faces a zero-direction vector.
- **Fix:** compute lookDX and lookDZ and fall back to x - 1, z when they are non-finite or within 0.000001.
- **Proof method:** `scripts/test/test_npc_pass12_round05.py` failed on the pre-fix tree and passed after the fix. Changed BETA NPC source was synced to its projects/hidden-gems map copy (Guidance keeps its map-specific branches with the same fixes). This is code/test proof, not Play proof.
- **Fix commit:** `a125e65b`
- **Test:** `scripts/test/test_npc_pass12_round05.py`
- **Before fix:** exit 1 (source assertion failed)
- **After fix:** exit 0 (pass; headless behaviour also runs when a Luau binary is present)
