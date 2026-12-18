# Card look pass 14 round 14 - family filter dark text stroke

**Status: TEST ONLY. 0 Studio Play frames.** No save, no publish. `SAVE-LOCK.md` read only.

- **Fault:** family filter labels were plain stone 12 px text on two dark fills with no dark edge, so the selected and unselected labels read weak at 320 px
- **Fix:** family filter buttons now carry a dark text stroke so the label reads on both fills at 320 px
- **Test:** `scripts/test/test_card_pass14_round14.py` failed first on the old source, then passed after the fix. BETA and map copies are byte-identical (`cmp` clean).
- **Scope:** card look files only; Boofy's 13 read-only files, map, movement, pickaxe, HUD, lighting and NPC files untouched; art left alone; no tween; BuilderSans only; neutral stone colours; one 8 px frame shape; one `TextScaled = true` in CardArt.
