# Card look pass 14 round 08 - not met tag dark plate

**Status: TEST ONLY. 0 Studio Play frames.** No save, no publish. `SAVE-LOCK.md` read only.

- **Fault:** the NOT MET tag sat on the 0.45 veil with no local backing, so bright cloth art still weakened the tag read at 320 px
- **Fix:** the NOT MET tag now sits on a quiet dark plate above the veil for a bold readable tag
- **Test:** `scripts/test/test_card_pass14_round08.py` failed first on the old source, then passed after the fix. BETA and map copies are byte-identical (`cmp` clean).
- **Scope:** card look files only; Boofy's 13 read-only files, map, movement, pickaxe, HUD, lighting and NPC files untouched; art left alone; no tween; BuilderSans only; neutral stone colours; one 8 px frame shape; one `TextScaled = true` in CardArt.
