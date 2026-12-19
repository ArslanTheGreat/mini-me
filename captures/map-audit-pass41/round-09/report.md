# Map audit pass 41 round 09 (TEST ONLY)

- **Fault:** RusticForms water kerb used only the +Z edge and X length, so Z-long water got a short kerb on the wrong edge.
- **Fix:** Accept water parts longer than 8 in X or Z; for Z-long parts put the kerb on the +X edge rotated 90 degrees with Size.Z length.
- **Guard:** `part("Water kerb", d.CFrame * CFrame.new(d.Size.X / 2, d.Size.Y / 2 + 0.3, 0) * CFrame.Angles(0, math.pi / 2, 0),`
- **Focused test:** `test_map_pass41_round9` failed first then passed (`Ran 1 test ... OK`); commit `9e19daca7`.
- **Pairs:** BETA and map copies are byte-identical (`cmp` OK).
- **Real Studio Play:** 0 Studio Play frames; no Studio bridge or PC is reachable from this cloud chat. Real Studio Play on TahaLaptop stays owed.

TEST ONLY. No Studio writes, no save, no publish. `SAVE-LOCK.md`, Boofy's 13 read-only files, protected `Pickaxe.luau`, movement, mine/mouth/seams/colours/payout and other lanes' files were not touched.
