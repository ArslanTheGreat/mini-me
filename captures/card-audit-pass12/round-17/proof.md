# Card look pass 12 round 17 - heritage rule quiet stone

**Status: TEST ONLY. 0 Studio Play frames.** No save, no publish. `SAVE-LOCK.md` read only.

- **Fault:** the heritage rule above the heritage line drew at full opacity, brighter than every other quiet page rule
- **Fix:** the heritage rule now sits at 0.5 transparency, matching the other quiet stone rules on the page
- **Test:** `scripts/test/test_card_pass12_round17.py` failed first on the old source, then passed after the fix. BETA and map copies are byte-identical (`cmp` clean).
- **Scope:** card look files only; Boofy's 13 read-only files, map, movement, pickaxe, HUD, lighting and NPC files untouched; art left alone; no tween; BuilderSans only; neutral stone colours; one 8 px frame shape; one `TextScaled = true` in CardArt.
