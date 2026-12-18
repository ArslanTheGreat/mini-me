# Pickaxe audit pass 42 round 19 - OreNodes.dress refuses a non-table Config.economy

- **Status:** `TEST ONLY`. Studio Play is not reachable from this cloud chat.
- **Play proof:** none claimed. 0 Studio Play frames; no fake Play claim or screenshot.
- **Fault found:** OreNodes.dress indexed Config.economy.pickByGrade when Config.economy was a truthy non-table.
- **Fix:** dress clears a non-table Config.economy to nil before the existing pickByGrade read; the pass 37 round 5 pin line is unchanged.
- **New vs earlier passes:** New in pass 42: pass 37 round 5 guarded pickByGrade and pass 38/39 guarded the node and count; Config.economy itself was not guarded.
- **Proof method:** the test failed first on the pre-fix tree (exit 1) and passed after the fix (exit 0). Focused pass 42 run: 20 tests OK. This is a code/test proof, not Play proof.
- **Test:** `scripts/test/test_pickaxe_pass42_round19.py`
- **Before fix:** exit 1 (expected fail)
- **After fix:** exit 0; focused pass 42 `Ran 20 tests in 0.008s OK`
- **Map copies:** synced byte-identical under `projects/hidden-gems` for the changed BETA file.
- **Commit:** `dd181589`
- **Rules kept:** TEST ONLY, 0 done, no Studio work, no save or publish; clip 8860 shape unchanged; Forge stat-driven one hit at contact frame in range unchanged; R6 C0 only, no RightShoulder.Transform, no R15; no swing pose values changed.
