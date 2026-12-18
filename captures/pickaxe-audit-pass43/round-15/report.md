# Pickaxe audit pass 43 round 15 - PickaxeTiers.forPick refuses a non-table tier list

- **Status:** `TEST ONLY`. Studio Play is not reachable from this cloud chat.
- **Play proof:** none claimed. 0 Studio Play frames; no fake Play claim or screenshot.
- **Fault found:** PickaxeTiers.forPick indexed and walked a non-table tiers list.
- **Fix:** forPick returns nil when PickaxeTiers.tiers is not a table.
- **New vs earlier passes:** New in pass 43: pass 29 round 4 guarded the pick value; the tier table itself was not guarded.
- **Proof method:** the test failed first on the pre-fix tree (exit 1) and passed after the fix (exit 0). Focused pass 43 run: 20 tests OK. This is a code/test proof, not Play proof.
- **Test:** `scripts/test/test_pickaxe_pass43_round15.py`
- **Before fix:** exit 1 (expected fail)
- **After fix:** exit 0; focused pass 43 `Ran 20 tests OK`
- **Map copies:** synced byte-identical under `projects/hidden-gems` for the changed BETA file.
- **Commit:** `e9478e41`
- **Rules kept:** TEST ONLY, 0 done, no Studio work, no save or publish; clip 8860 shape unchanged; Forge stat-driven one hit at contact frame in range unchanged; R6 C0 only, no RightShoulder.Transform, no R15; no swing pose values changed.
