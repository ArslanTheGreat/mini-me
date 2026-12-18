# Card look pass 14 round 07 - page stat strip inner left side line

**Status: TEST ONLY. 0 Studio Play frames.** No save, no publish. `SAVE-LOCK.md` read only.

- **Fault:** the page stat strip had top and foot rules but no inner side line, so it did not line up with the description box at 320 px
- **Fix:** the page stat strip now has a quiet inner left stone side line aligned with the description box
- **Test:** `scripts/test/test_card_pass14_round07.py` failed first on the old source, then passed after the fix. BETA and map copies are byte-identical (`cmp` clean).
- **Scope:** card look files only; Boofy's 13 read-only files, map, movement, pickaxe, HUD, lighting and NPC files untouched; art left alone; no tween; BuilderSans only; neutral stone colours; one 8 px frame shape; one `TextScaled = true` in CardArt.
