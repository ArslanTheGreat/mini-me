# Card look pass 13 round 09 - description box inner side line

**Status: TEST ONLY. 0 Studio Play frames.** No save, no publish. `SAVE-LOCK.md` read only.

- **Fault:** the description box had top and foot rules plus an outer edge but no inner side line, so the ability block looked loose on the left at 320 px
- **Fix:** the description box now has a quiet inner stone side line just left of the ability sentence
- **Test:** `scripts/test/test_card_pass13_round09.py` failed first on the old source, then passed after the fix. BETA and map copies are byte-identical (`cmp` clean).
- **Scope:** card look files only; Boofy's 13 read-only files, map, movement, pickaxe, HUD, lighting and NPC files untouched; art left alone; no tween; BuilderSans only; neutral stone colours; one 8 px frame shape; one `TextScaled = true` in CardArt.
