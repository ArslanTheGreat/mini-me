# Map audit pass 41 round 06 (TEST ONLY)

- **Fault:** RusticLook wall moss always used the +Z face and X width, so Z-long walls got moss floating on the wrong face and size.
- **Fix:** Choose the +Z face when Size.X >= Size.Z, else use the +X face with a 90 degree yaw and Size.Z width; mossPatch validates the yaw and adds it to the existing jitter.
- **Guard:** `local face = d.Position + Vector3.new(d.Size.X / 2 + 0.12, -d.Size.Y / 2 + 1.2, d.Position.Z)`
- **Focused test:** `test_map_pass41_round6` failed first then passed (`Ran 1 test ... OK`); commit `9e19daca7`.
- **Pairs:** BETA and map copies are byte-identical (`cmp` OK).
- **Real Studio Play:** 0 Studio Play frames; no Studio bridge or PC is reachable from this cloud chat. Real Studio Play on TahaLaptop stays owed.

TEST ONLY. No Studio writes, no save, no publish. `SAVE-LOCK.md`, Boofy's 13 read-only files, protected `Pickaxe.luau`, movement, mine/mouth/seams/colours/payout and other lanes' files were not touched.
