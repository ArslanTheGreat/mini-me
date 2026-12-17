# CARD-AUDIT-PASS1 - floating cards wider (Yu-Gi-Oh! / Pokemon layout), Pass 1

Pass 1 of the floating-cards lane, starting from the restored v794 baseline (`cdca180f`).
Master's words of 17 Dec 2026: "the floating cards need an update. Make them wider and more
like Yu-Gi-Oh or Pokemon cards, and make them look nice."

- **Proof level:** TEST ONLY. **0 Studio Play frames** in this pass. No save, no publish.
  `SAVE-LOCK.md` untouched. Boofy's 13 read-only files and the 5 protected R6 files untouched.
- **Method:** 20 fresh rounds. Each round writes a failing test first, makes a real fix,
  runs the focused test to green, records the round here, adds a `docs/PROOF-LEDGER.md` row,
  posts a `FROM: BUCK` `claim holds;` heading in Central time, and pushes to `main`.
- **Design start:** `CardArt` face 72 x 130 (0.554) becomes 96 x 140 (0.686, the Yu-Gi-Oh!
  ratio and close to Pokemon 0.716). Portrait art, the 22 uploaded picture ids and the
  fallback face stay unchanged. The long-form numbers are in `docs/CARD-UI-SPEC.md` section 13.

## Round 1 - fresh research with sources and rarity shine

- **Fault / gap:** the old research page was written for the thin 72 x 130 card and did not
  record rarity shine or the 96 x 140 target.
- **Fix:** rewrote `docs/CARD-LOOK-RESEARCH.md` from current guides read on 2026-12-17
  (Zukan, TCG Protectors 7 Oct 2026, MyDex 9 Oct 2026, GetCardex, UltraBall, TurnZero,
  Yugipedia Rarity/Ultimate Rare/Secret Rare, CollectorDream 29 Oct 2026, rip.fan 11 Oct 2026,
  Misprint.com, RbxUiStudio, Playqub). Records frame, art window, title bar, text box, stats
  and rarity shine for both games, the no-gold/no-rainbow/no-halo card rules, and the
  96 x 140 mapping.
- **Test:** `scripts/test/test_card_pass1_round01.py` (3 tests) failed first on the old page,
  then passed.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 2 - wider card geometry 96 x 140 and art window

- **Fault / gap:** the card face was 72 x 130 (0.554) with a 60 x 56 art window at 6, 6, so it read as a thin tile.
- **Fix:** `CardArt.W` / `CardArt.H` are now 96 x 140 (0.686, the Yu-Gi-Oh! ratio, close to Pokemon 0.716). `CardArt.PICTURE` is 84 x 50 at 6, 40, full inner width under a 30 px title band. `docs/UI-CONTRACT.md` `card-art` row and `test_ui_contract.check_card_art` follow the new 84 x 50 at 6, 40 window; `test_card_pictures` pin updated; `docs/CARD-UI-SPEC.md` section 13 added. Map copy byte-identical.
- **Test:** `scripts/test/test_card_pass1_round02.py` (3 tests) failed first, then passed; `test_card_plate`, `test_card_pictures`, `test_card_look_redesign`, `test_ui_contract` green.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 3 - title bar and name at the top

- **Fault / gap:** the name sat in the lower footer; Yu-Gi-Oh! and Pokemon put the name in a solid bar across the top.
- **Fix:** `CardArt.TITLE_BAR` 84 x 32 at 6, 6 and `CardArt.TITLE_RULE` 84 x 1 at 6, 37 added; `CardArt.NAME` moved to 76 x 32 at 10, 6 inside the bar; name label uses the measured 16 / 14 / 13 px sizes in the new row, wraps, never truncates, and is vertically centred. Title bar is built before the art window.
- **Test:** `scripts/test/test_card_pass1_round03.py` (3 tests) failed first, then passed; card plate, picture, look and UI contract guards green. Map copy byte-identical.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 4 - bold stone frame, 2 px rim and 1 px hairline

- **Fault / gap:** the old card had a flat 1 px sketch look; the new card needs the bold continuous frame a trading card has.
- **Fix:** added `CardArt.FRAME_W = 2`; neutral stone colours `FRAME #362F28`, `FRAME_RIM #6E675C`, `FRAME_INK #171310`, `TITLE_BAR_INK #2A2420`; root uses `FRAME`; 2 px Border `UIStroke` `Rim`; 1 px inner hairline frame at 2, 2 of 92 x 136 (`Frame line`); title rule now `FRAME_RIM`. One 8 px rounded shape, no gold, no purple frame, no banned finish words.
- **Test:** `scripts/test/test_card_pass1_round04.py` (3 tests) failed first, then passed; card plate, picture, look and UI contract guards green. Map copy byte-identical.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 5 - framed art window with a portrait stage

- **Fault / gap:** the wider 84 x 50 art window would stretch her fallback face across 84 px; there was no art edge.
- **Fix:** `CardArt.STAGE` 54 x 50 at 15, 0 inside the art window; `portrait(art, g)` draws the same head parts inside a clipped stage, so the face keeps the old 60 x 56 proportion. Added 1 px `Art edge` Border `UIStroke` in `FRAME_INK`. `portrait(art, g)` still runs before the picture layer; picture Crop, ZIndex 2, parent root unchanged.
- **Test:** `scripts/test/test_card_pass1_round05.py` (3 tests) failed first, then passed; card plate, picture, look and UI contract guards green. Map copy byte-identical.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 6 - rarity strip replaces the old footer plate

- **Fault / gap:** the rarity word floated on the old footer plate; a trading card has a full-width strip under the art and above the text box.
- **Fix:** removed `CardArt.FOOTER` and the `Footer` frame; added `RARITY_BAR` 84 x 14 at 6, 91 (solid `RARITY_BAR_INK #191614`) and moved `RARITY` to 76 x 14 at 10, 91. Strip is built after the art and before the band; rarity word stays 12 px BuilderSans in the rank colour.
- **Test:** `scripts/test/test_card_pass1_round06.py` (2 tests) failed first, then passed; card plate, picture, look and UI contract guards green. Map copy byte-identical.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 7 - full-height band and token inside the art

- **Fault / gap:** band was 3 x 118 at 6, 6 (stopped at 124); token sat at 56, 6 outside the new art window.
- **Fix:** added `BAND` 3 x 128 at 6, 6 (6..134, inner pad) and `TOKEN` 10 x 10 at 80, 40 (top right of the 84 x 50 art). Band and token use their rects; all five rank shapes (square, circle, triangle, diamond, ring) and the `Token` attribute are kept.
- **Test:** `scripts/test/test_card_pass1_round07.py` (3 tests) failed first, then passed; card plate, picture, look and UI contract guards green. Map copy byte-identical.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 8 - framed text box with ability line

- **Fault / gap:** the card had no text box; the lower half was just footer rows.
- **Fix:** added `TEXT_BOX` 84 x 28 at 6, 106 (`TEXT_BOX_INK #161311`) with 1 px `Text box edge` Border `UIStroke` in `FRAME_RIM`; `ABILITY` 76 x 13 at 10, 107 and `STAT` 76 x 13 at 10, 121. Ability line is the short name from `abilityParts(g)` at 12 px BuilderSansBold in paper white; the full sentence stays on the tap page.
- **Test:** `scripts/test/test_card_pass1_round08.py` (3 tests) failed first, then passed; card plate, picture, look and UI contract guards green. Map copy byte-identical.
- **Proof:** TEST ONLY, 0 Studio Play frames.

<!-- NEXT-ROUND -->
