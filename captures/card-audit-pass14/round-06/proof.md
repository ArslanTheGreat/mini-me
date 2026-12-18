# Card look pass 14 round 06 - description box right inner side line

**Status: TEST ONLY. 0 Studio Play frames.** No save, no publish. `SAVE-LOCK.md` read only.

- **Fault:** the description box had a left inner side line but no right line, so the ability block looked open on the right at 320 px
- **Fix:** the description box now has a quiet right inner stone side line balancing the left side
- **Test:** `scripts/test/test_card_pass14_round06.py` failed first on the old source, then passed after the fix. BETA and map copies are byte-identical (`cmp` clean).
- **Scope:** card look files only; Boofy's 13 read-only files, map, movement, pickaxe, HUD, lighting and NPC files untouched; art left alone; no tween; BuilderSans only; neutral stone colours; one 8 px frame shape; one `TextScaled = true` in CardArt.
