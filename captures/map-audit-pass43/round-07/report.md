# Map audit pass 43 round 07 (TEST ONLY)

- **Fault:** The root flare was tilted +24 degrees around Z, which raised the outer end of each root and left it floating above the ground.
- **Fix:** Tilt the root flare -24 degrees around Z so the outer end slopes down into the ground and the inner end meets the trunk.
- **Guard:** `CFrame.Angles(0, 0, math.rad(-24))`
- **Focused test:** `test_map_pass43_round07` failed first then passed (`Ran 1 test ... OK`); fix/tests commit `fb1469564`.
- **Pairs:** BETA and map copies are byte-identical (`cmp` OK).
- **Real Studio Play:** 0 Studio Play frames; no Studio bridge or PC is reachable from this cloud chat. Real Studio Play on TahaLaptop stays owed.

TEST ONLY. No Studio writes, no save, no publish. `SAVE-LOCK.md`, Boofy's 13 read-only files, protected `Pickaxe.luau`, `Tools.luau`, movement, mine/mouth/seams/colours/payout and other lanes' files were not touched.
