# Card look pass 14 round 12 - tier header dark text stroke

**Status: TEST ONLY. 0 Studio Play frames.** No save, no publish. `SAVE-LOCK.md` read only.

- **Fault:** the binder tier header was plain rarity-coloured 12 px text over the page band with no dark edge, so pale tiers thinned at 320 px
- **Fix:** each binder tier header now carries a dark text stroke so the rarity label stays sharp at 320 px
- **Test:** `scripts/test/test_card_pass14_round12.py` failed first on the old source, then passed after the fix. BETA and map copies are byte-identical (`cmp` clean).
- **Scope:** card look files only; Boofy's 13 read-only files, map, movement, pickaxe, HUD, lighting and NPC files untouched; art left alone; no tween; BuilderSans only; neutral stone colours; one 8 px frame shape; one `TextScaled = true` in CardArt.
