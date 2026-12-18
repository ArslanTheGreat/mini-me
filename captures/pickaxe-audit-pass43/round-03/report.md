# Pickaxe audit pass 43 round 3 - MineLifeClient.swingGap refuses a non-finite HIT_INTERVAL fallback

- **Status:** `TEST ONLY`. Studio Play is not reachable from this cloud chat.
- **Play proof:** none claimed. 0 Studio Play frames; no fake Play claim or screenshot.
- **Fault found:** MineLifeClient.swingGap fell back to a non-number, NaN, zero or infinite HIT_INTERVAL instead of 0.66.
- **Fix:** swingGap checks the HIT_INTERVAL fallback is a finite positive number and returns 0.66 otherwise.
- **New vs earlier passes:** New in pass 43: pass 15 round 17 was superseded by the v794 restore; the fallback is guarded again.
- **Proof method:** the test failed first on the pre-fix tree (exit 1) and passed after the fix (exit 0). Focused pass 43 run: 20 tests OK. This is a code/test proof, not Play proof.
- **Test:** `scripts/test/test_pickaxe_pass43_round03.py`
- **Before fix:** exit 1 (expected fail)
- **After fix:** exit 0; focused pass 43 `Ran 20 tests OK`
- **Map copies:** synced byte-identical under `projects/hidden-gems` for the changed BETA file.
- **Commit:** `e9478e41`
- **Rules kept:** TEST ONLY, 0 done, no Studio work, no save or publish; clip 8860 shape unchanged; Forge stat-driven one hit at contact frame in range unchanged; R6 C0 only, no RightShoulder.Transform, no R15; no swing pose values changed.
