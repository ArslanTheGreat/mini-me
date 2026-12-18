# Card look pass 12 round 03 - heritage line contrast

**Status: TEST ONLY. 0 Studio Play frames.** No save, no publish. `SAVE-LOCK.md` read only.

- **Fault:** the heritage line on the description page used her raw trim colour, which can be dark on the dark stone panel
- **Fix:** the heritage line now blends its trim colour 55 percent toward PAPER so it reads on stone while keeping her family tint
- **Test:** `scripts/test/test_card_pass12_round03.py` failed first on the old source, then passed after the fix. BETA and map copies are byte-identical (`cmp` clean).
- **Scope:** card look files only; Boofy's 13 read-only files, map, movement, pickaxe, HUD, lighting and NPC files untouched; art left alone; no tween; BuilderSans only; neutral stone colours; one 8 px frame shape; one `TextScaled = true` in CardArt.
