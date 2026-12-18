# Map audit pass 37 round 14 (TEST ONLY)

- **Fault:** Board.equip: non-Player Instance passes the old Instance guard and reaches isOwner and Character.
- **Fix:** Reject a non-Player Instance before isOwner while keeping the old guard.
- **Guard:** `if typeof(player) == "Instance" and not player:IsA("Player") then`
- **Focused test:** `test_map_pass37_round14` failed first then passed (`Ran 1 test ... OK`); commit `1140324d8`.
- **Pairs:** BETA and map copies are byte-identical (`cmp` OK).
- **Real Studio Play:** 0 Studio Play frames; no Studio bridge or PC is reachable from this cloud chat. Real Studio Play on TahaLaptop stays owed.

TEST ONLY. No Studio writes, no save, no publish. `SAVE-LOCK.md`, Boofy's 13 read-only files, protected `Pickaxe.luau`, movement, mine interior/seams/payout/mouth/light and other lanes' files were not touched.
