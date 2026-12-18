# Card look pass 12 round 12 - detail mount base line

**Status: TEST ONLY. 0 Studio Play frames.** No save, no publish. `SAVE-LOCK.md` read only.

- **Fault:** the flipped detail card sleeve had no bottom base line, so its lower edge read flat against the stone panel
- **Fix:** the detail mount now has a 1 px dark base line inside the bottom of its sleeve
- **Test:** `scripts/test/test_card_pass12_round12.py` failed first on the old source, then passed after the fix. BETA and map copies are byte-identical (`cmp` clean).
- **Scope:** card look files only; Boofy's 13 read-only files, map, movement, pickaxe, HUD, lighting and NPC files untouched; art left alone; no tween; BuilderSans only; neutral stone colours; one 8 px frame shape; one `TextScaled = true` in CardArt.
