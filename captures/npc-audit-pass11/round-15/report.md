# NPC audit pass 11 round 15 - Guidance.seamSpot validates the player root position

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** Guidance.seamSpot read root.Position from any BasePart root without checking finite coordinates, so a corrupt root position produced NaN seam distances.
- **Fix:** start from SPAWN, read root.Position only when root is a BasePart and all three coordinates are finite, and use that position as from.
- **Proof method:** `scripts/test/test_npc_pass11_round15.py` failed on the pre-fix tree and passed after the fix. Changed BETA NPC source was synced to its projects/hidden-gems map copy. This is code/test proof, not Play proof.
- **Fix commit:** `8a776a4d`
- **Test:** `scripts/test/test_npc_pass11_round15.py`
- **Before fix:** exit 1 (source assertion failed)
- **After fix:** exit 0 (pass; headless behaviour also runs when a Luau binary is present)
