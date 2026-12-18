# Card look pass 14 round 05 - description page frame corner caps

**Status: TEST ONLY. 0 Studio Play frames.** No save, no publish. `SAVE-LOCK.md` read only.

- **Fault:** the description page frame had top and base rules but plain corners, so the page frame read thin at 320 px
- **Fix:** the description page frame now gets quiet stone corner caps matching the card face frame corners
- **Test:** `scripts/test/test_card_pass14_round05.py` failed first on the old source, then passed after the fix. BETA and map copies are byte-identical (`cmp` clean).
- **Scope:** card look files only; Boofy's 13 read-only files, map, movement, pickaxe, HUD, lighting and NPC files untouched; art left alone; no tween; BuilderSans only; neutral stone colours; one 8 px frame shape; one `TextScaled = true` in CardArt.
