# Card look pass 14 round 01 - card face frame corner caps

**Status: TEST ONLY. 0 Studio Play frames.** No save, no publish. `SAVE-LOCK.md` read only.

- **Fault:** the card face frame read as a thin outline on bright phone screens and its corners had no bold stone cap at 320 px
- **Fix:** the card face frame now gets quiet stone corner caps that thicken the frame read without a new shape
- **Test:** `scripts/test/test_card_pass14_round01.py` failed first on the old source, then passed after the fix. BETA and map copies are byte-identical (`cmp` clean).
- **Scope:** card look files only; Boofy's 13 read-only files, map, movement, pickaxe, HUD, lighting and NPC files untouched; art left alone; no tween; BuilderSans only; neutral stone colours; one 8 px frame shape; one `TextScaled = true` in CardArt.
