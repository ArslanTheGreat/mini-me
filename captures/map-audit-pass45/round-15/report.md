# Map audit pass 45 round 15 (TEST ONLY)

- **Map file:** `projects/hidden-gems-beta/src/server/RusticLook.luau` and byte-identical map copy `projects/hidden-gems/Server/RusticLook.luau`.
- **Function:** Look.heights down ramp
- **Fault:** The hidden down ramp centre at z 963 with length 24 ran past both the landing edge z 955 and the street z 971.8, off the stair line.
- **Fix:** Compute the hidden down ramp from the landing edge z 955 to the street z 971.8, run 16.8, top face on the step line.
- **Guard:** `CFrame.new(3760, rampMidY - 0.3 * math.cos(downAngle), 963.4 - 0.3 * math.sin(downAngle)) * CFrame.Angles(downAngle, 0, 0)`
- **Focused test:** `test_map_pass45_round15` failed first then passed (`Ran 1 test ... OK`); fix/tests commit `85fc1188a`.
- **Pairs:** BETA and map copies are byte-identical (`cmp` OK).
- **Real Studio Play:** 0 Studio Play frames; no Studio bridge or PC is reachable from this cloud chat. Real Studio Play on TahaLaptop stays owed.

TEST ONLY. No Studio writes, no save, no publish. `SAVE-LOCK.md`, Boofy's 13 read-only files, protected `Pickaxe.luau`, `Tools.luau`, movement, mine/mouth/seams/colours/payout and other lanes' files were not touched.
