# Map audit pass 43 round 09 (TEST ONLY)

- **Fault:** The hoist rope hung from the middle of the arm at x + 2.5 while the hook sat at x + 6.2, so the rope missed the hook and its top pierced the arm.
- **Fix:** Move the hook to y 6.9, place the rope at the hook X + 6.2 with height 0.66 and centre y 7.57 so it meets the arm underside and the hook top.
- **Guard:** `local rope = part(model, "Hoist rope", Vector3.new(0.12, 0.66, 0.12), hoistAt + Vector3.new(6.2, 7.57, 0)`
- **Focused test:** `test_map_pass43_round09` failed first then passed (`Ran 1 test ... OK`); fix/tests commit `fb1469564`.
- **Pairs:** BETA and map copies are byte-identical (`cmp` OK).
- **Real Studio Play:** 0 Studio Play frames; no Studio bridge or PC is reachable from this cloud chat. Real Studio Play on TahaLaptop stays owed.

TEST ONLY. No Studio writes, no save, no publish. `SAVE-LOCK.md`, Boofy's 13 read-only files, protected `Pickaxe.luau`, `Tools.luau`, movement, mine/mouth/seams/colours/payout and other lanes' files were not touched.
