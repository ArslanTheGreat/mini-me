# Card look pass 12 round 09 - reveal line neutral stone

**Status: TEST ONLY. 0 Studio Play frames.** No save, no publish. `SAVE-LOCK.md` read only.

- **Fault:** the reveal caption under the big card used the gold accent Color3.fromRGB(186, 146, 84), the last gold accent in the card client
- **Fix:** the reveal caption now uses neutral stone Color3.fromRGB(214, 201, 176)
- **Test:** `scripts/test/test_card_pass12_round09.py` failed first on the old source, then passed after the fix. BETA and map copies are byte-identical (`cmp` clean).
- **Scope:** card look files only; Boofy's 13 read-only files, map, movement, pickaxe, HUD, lighting and NPC files untouched; art left alone; no tween; BuilderSans only; neutral stone colours; one 8 px frame shape; one `TextScaled = true` in CardArt.
