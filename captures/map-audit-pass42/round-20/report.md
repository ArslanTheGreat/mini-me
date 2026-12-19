# Map audit pass 42 round 20 (TEST ONLY)

- **Fault:** The winch drum was rotated 90 degrees around Z, so its axle stood vertical, and the crank at x 0.9 was 0.15 studs off the drum end.
- **Fix:** Leave the drum on its horizontal X axle and move the crank to x 0.75, z 0.3 so the crank bar meets the drum end.
- **Guard:** `bx("Winch handle", cf * CFrame.new(0.75, 1.5, 0.3)`
- **Focused test:** `test_map_pass42_round20` failed first then passed (`Ran 1 test ... OK`); commit `67696f25b`.
- **Pairs:** BETA and map copies are byte-identical (`cmp` OK).
- **Real Studio Play:** 0 Studio Play frames; no Studio bridge or PC is reachable from this cloud chat. Real Studio Play on TahaLaptop stays owed.

TEST ONLY. No Studio writes, no save, no publish. `SAVE-LOCK.md`, Boofy's 13 read-only files, protected `Pickaxe.luau`, `Tools.luau`, movement, mine/mouth/seams/colours/payout and other lanes' files were not touched.
