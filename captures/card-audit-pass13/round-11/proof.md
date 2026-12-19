# Card look pass 13 round 11 - selected family filter stronger fill

**Status: TEST ONLY. 0 Studio Play frames.** No save, no publish. `SAVE-LOCK.md` read only.

- **Fault:** selected and unselected filters shared the same dark fill, so the active filter barely stood apart at 320 px
- **Fix:** the selected family filter now lifts on a slightly lighter neutral stone fill
- **Test:** `scripts/test/test_card_pass13_round11.py` failed first on the old source, then passed after the fix. BETA and map copies are byte-identical (`cmp` clean).
- **Scope:** card look files only; Boofy's 13 read-only files, map, movement, pickaxe, HUD, lighting and NPC files untouched; art left alone; no tween; BuilderSans only; neutral stone colours; one 8 px frame shape; one `TextScaled = true` in CardArt.
