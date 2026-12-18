# Map audit pass 36 round 08 (TEST ONLY)

- **Fault:** Wallet.ensure accepts bad input: non-Player Instance reaches Save.profile.
- **Fix:** Reject an Instance that is not a Player before Save.profile.
- **Guard:** `if typeof(player) ~= "Instance" or not player:IsA("Player") then`
- **Focused test:** `test_map_pass36_round8` failed first then passed (`Ran 1 test in ... OK`); commit `1142c0800`.
- **Pairs:** BETA and map copies are byte-identical (`cmp` OK).
- **Real Studio Play:** 0 Studio Play frames; no Studio bridge or PC is reachable from this cloud chat. Real Studio Play on TahaLaptop stays owed.

TEST ONLY. No Studio writes, no save, no publish. `SAVE-LOCK.md`, Boofy's 13 read-only files, protected `Pickaxe.luau`, movement, mine interior/seams/payout/mouth/light and other lanes' files were not touched.
