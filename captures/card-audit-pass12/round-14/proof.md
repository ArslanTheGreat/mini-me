# Card look pass 12 round 14 - back inset foot line

**Status: TEST ONLY. 0 Studio Play frames.** No save, no publish. `SAVE-LOCK.md` read only.

- **Fault:** the floating card back inset had a top line but no bottom line, so its inset frame read one-sided
- **Fix:** the card back inset now has a quiet 1 px neutral stone foot line at 0.95
- **Test:** `scripts/test/test_card_pass12_round14.py` failed first on the old source, then passed after the fix. BETA and map copies are byte-identical (`cmp` clean).
- **Scope:** card look files only; Boofy's 13 read-only files, map, movement, pickaxe, HUD, lighting and NPC files untouched; art left alone; no tween; BuilderSans only; neutral stone colours; one 8 px frame shape; one `TextScaled = true` in CardArt.
