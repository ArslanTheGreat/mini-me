# Card look pass 14 round 03 - card face stat line dark stroke

**Status: TEST ONLY. 0 Studio Play frames.** No save, no publish. `SAVE-LOCK.md` read only.

- **Fault:** the LV and BOND stat line on the card face had no dark edge and could thin out over the dark text box at 320 px
- **Fix:** the card face stat line now carries a dark title ink stroke to stay crisp at 320 px
- **Test:** `scripts/test/test_card_pass14_round03.py` failed first on the old source, then passed after the fix. BETA and map copies are byte-identical (`cmp` clean).
- **Scope:** card look files only; Boofy's 13 read-only files, map, movement, pickaxe, HUD, lighting and NPC files untouched; art left alone; no tween; BuilderSans only; neutral stone colours; one 8 px frame shape; one `TextScaled = true` in CardArt.
