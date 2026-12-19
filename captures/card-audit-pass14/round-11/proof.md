# Card look pass 14 round 11 - binder mount right side line

**Status: TEST ONLY. 0 Studio Play frames.** No save, no publish. `SAVE-LOCK.md` read only.

- **Fault:** the binder mount sleeve had a left side line but its right edge was still open at 320 px
- **Fix:** each binder card mount now closes with a quiet stone right side line
- **Test:** `scripts/test/test_card_pass14_round11.py` failed first on the old source, then passed after the fix. BETA and map copies are byte-identical (`cmp` clean).
- **Scope:** card look files only; Boofy's 13 read-only files, map, movement, pickaxe, HUD, lighting and NPC files untouched; art left alone; no tween; BuilderSans only; neutral stone colours; one 8 px frame shape; one `TextScaled = true` in CardArt.
