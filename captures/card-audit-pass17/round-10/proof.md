# Card look pass 17 round 10 - dark core inside ability pill

**Status: TEST ONLY. 0 Studio Play frames.** No save, no publish. `SAVE-LOCK.md` read only.

- **Readability fault at 320 px:** the ability pill tint was mid-tone cloth, so the 12 px ability name had weak contrast at 320 px
- **Fix:** a dark Pill core 0.94 by 0.84 at 0.02, 0.08 inside the pill with INK at 0.4 transparency, ZIndex 4 sits behind the ability name
- **Before vs after:** synthetic SVG mockups, NOT Studio Play frames. Card face mock [before-face.svg](before-face.svg) -> [after-face.svg](after-face.svg) (12496 -> 12496 bytes) shown at actual 96 x 140 size on a 320 px-like phone and at 2x zoom. Description page mock [before-page.svg](before-page.svg) -> [after-page.svg](after-page.svg) (3707 -> 3802 bytes) at 320 px wide. Rendered pass 17 feature counts: FACE_FEATURES=8 PAGE_FEATURES=1 -> FACE_FEATURES=8 PAGE_FEATURES=2 .
- **Test:** `scripts/test/test_card_pass17_round10.py` failed first on the old source in the pass 17 failing-first run, then passed after the fix. BETA and map copies are byte-identical (`cmp` clean).
- **Scope:** card look files only; Boofy's 13 read-only files, map, movement, pickaxe, HUD, lighting and NPC files untouched; art left alone; no tween; BuilderSans only; neutral stone colours; subtle rank cues only; one 8 px frame shape; one `TextScaled = true` in CardArt. pill tint, lead block, edge tick, 12 px pill text and one TextScaled = true helper kept; no new shape. SVG files are synthetic mockups, not Studio Play frames.
