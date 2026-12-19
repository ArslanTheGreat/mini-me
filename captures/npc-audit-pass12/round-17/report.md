# NPC audit pass 12 round 17 - Guidance.boardPad validates board and post positions

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** Guidance.boardPad placed the tap pad from raw board and post Position and Size fields, so a non-finite board or post sent the pad to NaN.
- **Fix:** validate bpos X, Y and Z, and use post Position.Y and Size.Y only when both are finite; otherwise keep y 3.0.
- **Proof method:** `scripts/test/test_npc_pass12_round17.py` failed on the pre-fix tree and passed after the fix. Changed BETA NPC source was synced to its projects/hidden-gems map copy (Guidance keeps its map-specific branches with the same fixes). This is code/test proof, not Play proof.
- **Fix commit:** `4d731a37`
- **Test:** `scripts/test/test_npc_pass12_round17.py`
- **Before fix:** exit 1 (source assertion failed)
- **After fix:** exit 0 (pass; headless behaviour also runs when a Luau binary is present)
