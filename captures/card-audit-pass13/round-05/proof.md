# Card look pass 13 round 05 - page heritage line above page base

**Status: TEST ONLY. 0 Studio Play frames.** No save, no publish. `SAVE-LOCK.md` read only.

- **Fault:** the heritage line box ran from 0.94 to 0.99 while the page base rule sits at 0.985, so the base crossed the text at 320 px
- **Fix:** the heritage line box now ends at 0.982, fully above the 0.985 page base rule
- **Test:** `scripts/test/test_card_pass13_round05.py` failed first on the old source, then passed after the fix. BETA and map copies are byte-identical (`cmp` clean).
- **Scope:** card look files only; Boofy's 13 read-only files, map, movement, pickaxe, HUD, lighting and NPC files untouched; art left alone; no tween; BuilderSans only; neutral stone colours; one 8 px frame shape; one `TextScaled = true` in CardArt.
