# Card look pass 13 round 03 - page pill text dark stroke

**Status: TEST ONLY. 0 Studio Play frames.** No save, no publish. `SAVE-LOCK.md` read only.

- **Fault:** the ability pill name sat as plain light text on a light cloth tint and lost edge contrast at 320 px
- **Fix:** the page ability pill name now carries the same dark title ink stroke at 0.5 transparency used on the title bar
- **Test:** `scripts/test/test_card_pass13_round03.py` failed first on the old source, then passed after the fix. BETA and map copies are byte-identical (`cmp` clean).
- **Scope:** card look files only; Boofy's 13 read-only files, map, movement, pickaxe, HUD, lighting and NPC files untouched; art left alone; no tween; BuilderSans only; neutral stone colours; one 8 px frame shape; one `TextScaled = true` in CardArt.
