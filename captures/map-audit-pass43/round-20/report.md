# Map audit pass 43 round 20 (TEST ONLY)

- **Fault:** The hidden up ramp under the street stair was tilted -rampAngle, so it rose away from the terrace and sat low at the deck end.
- **Fix:** Tilt the up ramp by +rampAngle like the down ramp, so it starts at street level on the south end and rises to the terrace deck on the north end.
- **Guard:** `CFrame.new(3760, (streetY + deckY) / 2 + 0.2, 878) * CFrame.Angles(rampAngle, 0, 0)`
- **Focused test:** `test_map_pass43_round20` failed first then passed (`Ran 1 test ... OK`); fix/tests commit `fb1469564`.
- **Pairs:** BETA and map copies are byte-identical (`cmp` OK).
- **Real Studio Play:** 0 Studio Play frames; no Studio bridge or PC is reachable from this cloud chat. Real Studio Play on TahaLaptop stays owed.

TEST ONLY. No Studio writes, no save, no publish. `SAVE-LOCK.md`, Boofy's 13 read-only files, protected `Pickaxe.luau`, `Tools.luau`, movement, mine/mouth/seams/colours/payout and other lanes' files were not touched.
