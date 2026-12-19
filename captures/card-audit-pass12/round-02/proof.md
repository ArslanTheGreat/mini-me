# Card look pass 12 round 02 - not-met zone dark stroke

**Status: TEST ONLY. 0 Studio Play frames.** No save, no publish. `SAVE-LOCK.md` read only.

- **Fault:** the NOT MET zone line on the veil had no dark stroke, so the zone name faded over bright art
- **Fix:** the zone line now gets a dark TITLE_BAR_INK text stroke at 0.45 transparency
- **Test:** `scripts/test/test_card_pass12_round02.py` failed first on the old source, then passed after the fix. BETA and map copies are byte-identical (`cmp` clean).
- **Scope:** card look files only; Boofy's 13 read-only files, map, movement, pickaxe, HUD, lighting and NPC files untouched; art left alone; no tween; BuilderSans only; neutral stone colours; one 8 px frame shape; one `TextScaled = true` in CardArt.
