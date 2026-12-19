# Card look pass 14 round 15 - detail mount left side line

**Status: TEST ONLY. 0 Studio Play frames.** No save, no publish. `SAVE-LOCK.md` read only.

- **Fault:** the standalone detail mount sleeve had top and base lines but no left side line, so the sleeve read open at 320 px
- **Fix:** the detail card mount now gets a quiet stone left side line to frame the sleeve
- **Test:** `scripts/test/test_card_pass14_round15.py` failed first on the old source, then passed after the fix. BETA and map copies are byte-identical (`cmp` clean).
- **Scope:** card look files only; Boofy's 13 read-only files, map, movement, pickaxe, HUD, lighting and NPC files untouched; art left alone; no tween; BuilderSans only; neutral stone colours; one 8 px frame shape; one `TextScaled = true` in CardArt.
