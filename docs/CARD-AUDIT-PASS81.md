# Card Audit Pass 81 - make the drawn fallback card good (TEST ONLY)

Base: `1620d9e78` (Card Audit Pass 80). Artifact commit `31b602afc`. TEST ONLY, 0 Studio Play frames, 0 Studio writes, no save, no publish. Lane only: `CardArt.luau` (BETA and map, byte-identical), Pass 81 audit/tests, `docs/CARD-FALLBACK-AUDIT.md`, captures and close-out docs. Boofy's 13 read-only HUD files, `Pickaxe.luau`, `Tools.luau`, `PickaxeJuice.luau`, card art, Gemkin data, Roster, GirlCards, FindTruth and FindGround are untouched. Palette, fonts and the art contract are unchanged.

## Target 1 - what each of the 43 drawn cards shows today

`docs/CARD-FALLBACK-AUDIT.md` holds a 43-row table generated from the real `CardArt.draw` under Luau with `CardArt.ART` all zero (the fallback state using 21 girls until art arrives), `met = true`, `count = 3`, `bond = 0.5`. Each row records the card's rarity/rank colour, stone palette (background, paper, cloth, eye, hair), family colour and crest, first-letter badge, rank badge and token, neutral portrait outlines, name and name size, rarity title, rank letter, ability, level/bond line, text minimum contrast, and UIScale at 132 px and 264 px width. The table is written by `scripts/test/card_fallback_audit.py --write`; `captures/card-audit-pass81/drawn-before.json` and `drawn-after.json` are the raw captures before and after the fix.

## Target 2 - does the drawn card read as the right card

- **Rarity and family palette:** the rarity colour, rank badge/token and stone palette are read from Roster, and the family colour and crest now show on every drawn fallback hero at top-left (43/43, exact family colour visible 43/43; 0/43 before). The crest keeps the stone-palette family colour and is behind the hero portrait when a painted picture exists.
- **Name and first letter:** every name is shown in full, 43/43, with no dots or cut; first-letter badges are now 43/43 (0/43 before), each matching the upper-case first letter of the displayed name.
- **Distinguish two girls of the same rarity:** no two girls draw the exact same card (duplicates 0 before and 0 after). Near pairs under contrast sum 110 are `bess/greta`, `lune/anwe`, `tavi/kit`, `hild/letty`, `nan/june`; their new first-letter badges, visible family crests and neutral outlines give each a distinct mark at a glance without changing the palette or font.
- **Small and full size:** every card uses UIScale 1.0 at 132 x 200 and 2.0 at 264 x 400 (before `[1.0]` and `[2.0]`, after the same), so a 132 px wide card does not look like a flat copy of full size.

## Target 3 - real faults found

1. **F1 missing visible family crest and family colour (R3/R4):** the old drawn card had a hidden crest only (0/43 visible, 0/43 exact family colour visible). It did not show which family the girl belongs to.
2. **F2 missing first letter (R2/R5):** drawn cards had no first-letter mark (letters 0/43).
3. **F3 unreadable portrait contrast (R8/R9):** before neutral outlines, eye contrast was under 3:1 on 33 girls, mouth on 20, hair on 40, collar on 39; minimum edge contrast was 0.00. Text contrast was already fine (minimum 5.42).
4. **Checked and not faults:** no two different girls drew the exact same card (0 duplicates); no name overflowed (43/43 full names, rook name size 13); text minimum contrast was 5.42 >= 4.5; scale was already 1.0 at 132 px and 2.0 at 264 px, so no look-alike fault.

## Target 4 - plain faults fixed inside lane, before and after proof

- **F1 fix:** for drawn fallback only (`if not CardArt.hasPicture(g)`), `CardArt.draw` now places `crest(hero, g.crest, g.familyColour, 0.04)` at 4,4, 20 x 20, ZIndex 26; `CardArt.crest` parts and cutout use `box.ZIndex + 1` so the crest renders above the hero box. The hidden crest in the portrait stays as before. Before: visible crest 0/43, family colour visible 0/43. After: 43/43 and 43/43.
- **F2 fix:** `CardArt.heroLetter` takes the upper-case first letter of the display name (fallback `?`); a 18 x 18 badge at 106,4 in the hero uses the existing `BuilderSansBold` line helper, `PAPER` on `TITLE_BAR_INK`, with rank-colour border. Before: letters 0/43. After: 43/43 matching names.
- **F3 fix:** `CardArt.edgeOf` picks one of the existing `FRAME_INK` / `PAPER` inks by luminance, and `CardArt.edgeStroke` adds a 1 px neutral edge. Eye and mouth backing edges use the skin-opposite ink, hair/fringe/collar edges use cloth-opposite ink (portrait and hero). Before: edges 0/43, minimum 0.00. After: edges 43/43, minimum 3.08 (eye/mouth) and 3.26 (hair/collar/fringe); every girl >= 3.0.
- **Proof:** `captures/card-audit-pass81/drawn-before.json` -> `drawn-after.json` and `captures/card-audit-pass81/before-after.md` show the per-girl drawn output before and after. Summary before -> after: visible crest 0 -> 43, crest exact 0 -> 43, family colour visible 0 -> 43, letters 0 -> 43, edges 0 -> 43, edge minimum 0.00 -> 3.08, text minimum 5.42 -> 5.42, duplicates 0 -> 0, names full 43 -> 43, scale [1.0]/[2.0] unchanged.
- **Taste call for Arslan - Recommendation: MONOGRAM keep both.** The first-letter badge and the top-left family crest together are the taste call (MONOGRAM). Recommendation: keep both. They use only existing palette and fonts, distinguish the near pairs, and the crest stays hidden when painted art arrives. If Arslan wants only one mark, keep the family crest and drop the letter badge, or the reverse; no other taste call is needed for the plain outline fix.

## Checks and close-out

- 20 fail-first rounds were written and failed before the edits: `captures/card-audit-pass81/fail-first.log` (20 failures). Focused 20 after: `captures/card-audit-pass81/focused.log`.
- Full card suite: `captures/card-audit-pass81/card-suite.log`.
- `proof_ledger --check`: `captures/card-audit-pass81/proof-ledger.log`; `queue_check`: `captures/card-audit-pass81/queue.log`; lane status OK with count mirror 11378 Python tests.
- 20 TEST ONLY ledger rows appended to `docs/PROOF-LEDGER.md` with artifact `31b602afc`; queue, handoff, where, current and Central-time FROM: BUCK board heading updated for Pass 81; Pass 81 added no decision rows: `docs/OWNER-DECISIONS.md` had 23 rows at base, and after the fresh origin merge with pickaxe feel pass 115 it has 28 rows (rows 24 to 28 preserved) with its count mirror note updated to 11378.
- Fresh origin check and merge: origin `02255e0a6` (pickaxe feel pass 115, Map Audit Pass 70, NPC audit pass 69) merged fresh keeping both sides in merge commit `fe79aedb7`, then origin `d7d7b80c8` (pickaxe feel pass 116, row 29 UNUSED-SET) merged fresh keeping both sides in merge commit `97cfdb986`; final merged count mirror 11378 Python tests (11338 + 20 pass 116 + 20 Pass 81); log `captures/card-audit-pass81/merge-heading.log`; push is `HEAD:main`.
