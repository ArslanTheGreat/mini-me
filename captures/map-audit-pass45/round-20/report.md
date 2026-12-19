# Map audit pass 45 round 20 (TEST ONLY)

- **Map file:** `projects/hidden-gems-beta/src/server/Claim.luau` and byte-identical map copy `projects/hidden-gems/Server/Claim.luau`.
- **Function:** buildPlot pads
- **Fault:** The claim pad and collect pad were 1.2 thick at y 0.5 with tops at base + 1.1, a 1.1 stud step up from the ground and plot pad top 0.4.
- **Fix:** Lower both pads to 0.4 thick at y 0.2 so their tops sit at base + 0.4, flush with the plot pad.
- **Guard:** `part(model, "Claim pad", Vector3.new(8, 0.4, 5), base + Vector3.new(0, 0.2, -half - 3)`
- **Focused test:** `test_map_pass45_round20` failed first then passed (`Ran 1 test ... OK`); fix/tests commit `85fc1188a`.
- **Pairs:** BETA and map copies are byte-identical (`cmp` OK).
- **Real Studio Play:** 0 Studio Play frames; no Studio bridge or PC is reachable from this cloud chat. Real Studio Play on TahaLaptop stays owed.

TEST ONLY. No Studio writes, no save, no publish. `SAVE-LOCK.md`, Boofy's 13 read-only files, protected `Pickaxe.luau`, `Tools.luau`, movement, mine/mouth/seams/colours/payout and other lanes' files were not touched.
