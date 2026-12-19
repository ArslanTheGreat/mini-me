# Card look pass 12 round 04 - ability sentence fixed size

**Status: TEST ONLY. 0 Studio Play frames.** No save, no publish. `SAVE-LOCK.md` read only.

- **Fault:** the ability sentence on the description page was TextScaled, so a long sentence shrank below the 12 px floor
- **Fix:** the ability sentence now holds a fixed 12 px BuilderSans wrap inside its description box
- **Test:** `scripts/test/test_card_pass12_round04.py` failed first on the old source, then passed after the fix. BETA and map copies are byte-identical (`cmp` clean).
- **Scope:** card look files only; Boofy's 13 read-only files, map, movement, pickaxe, HUD, lighting and NPC files untouched; art left alone; no tween; BuilderSans only; neutral stone colours; one 8 px frame shape; one `TextScaled = true` in CardArt.
