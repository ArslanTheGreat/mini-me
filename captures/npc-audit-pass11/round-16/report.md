# NPC audit pass 11 round 16 - Guidance.starterSpot validates the starter rock position

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** Guidance.starterSpot returned rock:GetPivot().Position or rock.Position without checking finite coordinates, so a bad starter rock sent the quest target to NaN.
- **Fix:** read the model pivot inside pcall and accept the model or BasePart position only when all three coordinates are finite.
- **Proof method:** `scripts/test/test_npc_pass11_round16.py` failed on the pre-fix tree and passed after the fix. Changed BETA NPC source was synced to its projects/hidden-gems map copy. This is code/test proof, not Play proof.
- **Fix commit:** `8a776a4d`
- **Test:** `scripts/test/test_npc_pass11_round16.py`
- **Before fix:** exit 1 (source assertion failed)
- **After fix:** exit 0 (pass; headless behaviour also runs when a Luau binary is present)
