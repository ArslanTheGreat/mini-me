# Map audit pass 53 round 04 (TEST ONLY)

- **Map file:** `projects/hidden-gems-beta/src/server/CuttingHouse.luau` and map copy `projects/hidden-gems/Server/CuttingHouse.luau`.
- **Area:** GiveShards argument
- **Fault:** CuttingControl GiveShards passed tonumber(arg) straight to Wallet.add, so negative, NaN, huge or fractional values could grant bad currency.
- **Fix:** Accept only a finite integer 1..10000; nil still defaults to 100; reject any other value with "bad amount".
- **Focused test:** `test_map_pass53_round04` failed first then passed (`Ran 20 tests ... OK`); fix/tests commit `09f343d7e`.
- **Pairs:** BETA and map copies are byte-identical (`cmp` OK).
- **Real Studio Play:** 0 Studio Play frames; no Studio bridge or PC is reachable from this cloud chat. Real Studio Play on TahaLaptop stays owed.

TEST ONLY. No Studio writes, no save, no publish. `SAVE-LOCK.md`, Boofy's 13 read-only files, protected `Pickaxe.luau`, `Tools.luau`, movement and the mine/mouth/seams/colours/payout were not touched.
