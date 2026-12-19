# Pickaxe audit pass 44 round 1 - PickaxeTiers.forPick refuses a non-table tier entry

- **Status:** `TEST ONLY`. Studio Play is not reachable from this cloud chat.
- **Play proof:** none claimed. 0 Studio Play frames; no fake Play claim or screenshot.
- **Fault found:** PickaxeTiers.forPick read tier.pick on a non-table tier entry and returned a non-table best tier.
- **Fix:** forPick compares tier.pick only when the entry and pick are typed, and returns nil when best is not a table.
- **New vs earlier passes:** Pass 43 round 15 guarded a non-table tiers list; forPick still indexed a non-table tier entry.
- **Proof method:** the test failed first on the pre-fix tree (exit 1) and passed after the fix (exit 0). This is a code/test proof, not Play proof.
- **Test:** `scripts/test/test_pickaxe_pass44_round01.py`
- **Before fix:** exit 1 (expected fail)
- **After fix:** exit 0; focused pass 44 `Ran 1 test OK`
- **Map copies:** synced byte-identical under `projects/hidden-gems/Shared/PickaxeTiers.luau`.
- **Commit:** `9558e4a7`
- **Rules kept:** TEST ONLY, 0 done, no Studio work, no save or publish; clip 8860 shape unchanged; Forge stat-driven one hit at contact frame in range unchanged; R6 C0 only, no RightShoulder.Transform, no R15; no swing pose values changed.
