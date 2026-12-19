# NPC audit pass 13 round 03 - People.stand passes the validated safeHome to place

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** People.stand validated home into safeHome but called place(model, home) with the raw value, so a home whose LookVector errors still reached place.
- **Fix:** Call place(model, safeHome) so only the validated home CFrame is used.
- **Proof method:** `scripts/test/test_npc_pass13_round03.py` failed on the pre-fix tree and passed after the fix. Changed BETA NPC source was synced to its projects/hidden-gems map copy (Guidance keeps its map-specific branches with the same fixes). This is code/test proof, not Play proof.
- **Fix commit:** `994edb35`
- **Test:** `scripts/test/test_npc_pass13_round03.py`
- **Before fix:** exit 1 (20 of 20 pass 13 tests failed on old source)
- **After fix:** exit 0 (pass; headless behaviour also runs when a Luau binary is present)
