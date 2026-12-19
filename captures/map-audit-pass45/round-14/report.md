# Map audit pass 45 round 14 (TEST ONLY)

- **Map file:** `projects/hidden-gems-beta/src/server/RusticLook.luau` and byte-identical map copy `projects/hidden-gems/Server/RusticLook.luau`.
- **Function:** Look.heights up ramp
- **Fault:** The hidden up ramp spanned z 866..890 at a 0.371 slope while the visible stair spans z 884..867, leaving the invisible ramp about 3 studs above the lower steps.
- **Fix:** Compute the hidden up ramp from the street at z 884 to the terrace edge z 867, rise deckY + 0.45 - streetY, top face on the step line, 17 long.
- **Guard:** `CFrame.new(3760, rampMidY - 0.3 * math.cos(rampAngle), 875.5 - 0.3 * math.sin(rampAngle)) * CFrame.Angles(rampAngle, 0, 0)`
- **Focused test:** `test_map_pass45_round14` failed first then passed (`Ran 1 test ... OK`); fix/tests commit `85fc1188a`.
- **Pairs:** BETA and map copies are byte-identical (`cmp` OK).
- **Real Studio Play:** 0 Studio Play frames; no Studio bridge or PC is reachable from this cloud chat. Real Studio Play on TahaLaptop stays owed.

TEST ONLY. No Studio writes, no save, no publish. `SAVE-LOCK.md`, Boofy's 13 read-only files, protected `Pickaxe.luau`, `Tools.luau`, movement, mine/mouth/seams/colours/payout and other lanes' files were not touched.
