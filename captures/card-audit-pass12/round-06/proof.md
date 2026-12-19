# Card look pass 12 round 06 - bond line fixed 12 px

**Status: TEST ONLY. 0 Studio Play frames.** No save, no publish. `SAVE-LOCK.md` read only.

- **Fault:** the LV and BOND line on the description page was TextScaled, so it could shrink under the 12 px floor on short pages
- **Fix:** the bond line now holds a fixed 12 px BuilderSansBold on its 12.6 px row
- **Test:** `scripts/test/test_card_pass12_round06.py` failed first on the old source, then passed after the fix. BETA and map copies are byte-identical (`cmp` clean).
- **Scope:** card look files only; Boofy's 13 read-only files, map, movement, pickaxe, HUD, lighting and NPC files untouched; art left alone; no tween; BuilderSans only; neutral stone colours; one 8 px frame shape; one `TextScaled = true` in CardArt.
