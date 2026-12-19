# Card look pass 12 round 16 - back spine line

**Status: TEST ONLY. 0 Studio Play frames.** No save, no publish. `SAVE-LOCK.md` read only.

- **Fault:** the floating card back was an unbroken dark stone slab with no binder-like inner detail
- **Fix:** the card back now has a quiet neutral stone binder spine line down its left side
- **Test:** `scripts/test/test_card_pass12_round16.py` failed first on the old source, then passed after the fix. BETA and map copies are byte-identical (`cmp` clean).
- **Scope:** card look files only; Boofy's 13 read-only files, map, movement, pickaxe, HUD, lighting and NPC files untouched; art left alone; no tween; BuilderSans only; neutral stone colours; one 8 px frame shape; one `TextScaled = true` in CardArt.
