# Card look pass 13 round 14 - scrollbars neutral frame rim stone

**Status: TEST ONLY. 0 Studio Play frames.** No save, no publish. `SAVE-LOCK.md` read only.

- **Fault:** binder and detail scrollbars used a warm brown 120, 104, 88 that read as a separate accent against the neutral stone card frame
- **Fix:** binder and detail scrollbars now use the shared neutral stone 110, 103, 92
- **Test:** `scripts/test/test_card_pass13_round14.py` failed first on the old source, then passed after the fix. BETA and map copies are byte-identical (`cmp` clean).
- **Scope:** card look files only; Boofy's 13 read-only files, map, movement, pickaxe, HUD, lighting and NPC files untouched; art left alone; no tween; BuilderSans only; neutral stone colours; one 8 px frame shape; one `TextScaled = true` in CardArt.
