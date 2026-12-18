# Pickaxe audit pass 43 round 1 - MineLifeClient.swingGap refuses an infinite tool Cooldown

- **Status:** `TEST ONLY`. Studio Play is not reachable from this cloud chat.
- **Play proof:** none claimed. 0 Studio Play frames; no fake Play claim or screenshot.
- **Fault found:** MineLifeClient.swingGap returned an infinite tool Cooldown as the gap between swings, freezing the pick.
- **Fix:** swingGap now requires a finite positive tool Cooldown before returning it.
- **New vs earlier passes:** New in pass 43: earlier passes guarded health and attribute types; swingGap still accepted an infinite Cooldown.
- **Proof method:** the test failed first on the pre-fix tree (exit 1) and passed after the fix (exit 0). This is a code/test proof, not Play proof.
- **Test:** `scripts/test/test_pickaxe_pass43_round01.py`
- **Before fix:** exit 1 (expected fail)
- **After fix:** exit 0; focused pass 43 `Ran 1 test OK`
- **Map copies:** synced byte-identical under `projects/hidden-gems` for the changed BETA file.
- **Commit:** `132f6160`
- **Rules kept:** TEST ONLY, 0 done, no Studio work, no save or publish; clip 8860 shape unchanged; Forge stat-driven one hit at contact frame in range unchanged; R6 C0 only, no RightShoulder.Transform, no R15; no swing pose values changed.
