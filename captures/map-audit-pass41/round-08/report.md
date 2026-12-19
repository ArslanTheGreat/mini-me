# Map audit pass 41 round 08 (TEST ONLY)

- **Fault:** RusticLook town cart had wheels only on the +Z side, so the -Z side had no wheels and the cart looked broken in the air.
- **Fix:** Loop side = -1, 1 for both regular wheels at z = side * 1.7 and broken wheels at z = side * 2.0.
- **Guard:** `part("Cart wheel", cf * CFrame.new(1.9, 1.1, side * 1.7)`
- **Focused test:** `test_map_pass41_round8` failed first then passed (`Ran 1 test ... OK`); commit `9e19daca7`.
- **Pairs:** BETA and map copies are byte-identical (`cmp` OK).
- **Real Studio Play:** 0 Studio Play frames; no Studio bridge or PC is reachable from this cloud chat. Real Studio Play on TahaLaptop stays owed.

TEST ONLY. No Studio writes, no save, no publish. `SAVE-LOCK.md`, Boofy's 13 read-only files, protected `Pickaxe.luau`, movement, mine/mouth/seams/colours/payout and other lanes' files were not touched.
