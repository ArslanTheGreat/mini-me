# Card look pass 12 round 18 - page frame bevel

**Status: TEST ONLY. 0 Studio Play frames.** No save, no publish. `SAVE-LOCK.md` read only.

- **Fault:** the card face had a stone frame bevel but the description page under it was a flat stone fill, so the two did not read as one object
- **Fix:** the description page now gets a Page bevel gradient matching the card face bevel
- **Test:** `scripts/test/test_card_pass12_round18.py` failed first on the old source, then passed after the fix. BETA and map copies are byte-identical (`cmp` clean).
- **Scope:** card look files only; Boofy's 13 read-only files, map, movement, pickaxe, HUD, lighting and NPC files untouched; art left alone; no tween; BuilderSans only; neutral stone colours; one 8 px frame shape; one `TextScaled = true` in CardArt.
