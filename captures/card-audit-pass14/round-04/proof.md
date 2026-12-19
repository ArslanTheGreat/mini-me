# Card look pass 14 round 04 - card face rank band divider rule

**Status: TEST ONLY. 0 Studio Play frames.** No save, no publish. `SAVE-LOCK.md` read only.

- **Fault:** the 3 px rank band pressed straight against the title, art and text rows with no dark rule between them at 320 px
- **Fix:** a quiet dark rule now separates the rank edge band from the card content for a bolder frame read
- **Test:** `scripts/test/test_card_pass14_round04.py` failed first on the old source, then passed after the fix. BETA and map copies are byte-identical (`cmp` clean).
- **Scope:** card look files only; Boofy's 13 read-only files, map, movement, pickaxe, HUD, lighting and NPC files untouched; art left alone; no tween; BuilderSans only; neutral stone colours; one 8 px frame shape; one `TextScaled = true` in CardArt.
