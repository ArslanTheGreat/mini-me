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

## Round 9 - stat strip LV n - BOND p%

- **Fault / gap:** the old card showed only `LEVEL n`, only when a count existed; bond did not show on the face, and bad numbers were not guarded.
- **Fix:** removed `CardArt.LEVEL` and the `Level` label; added the `Stats` line in `CardArt.STAT` (76 x 13 at 10, 121) at 12 px BuilderSansExtraBold in `LINE_INK`, `LV %d - BOND %d%%`. Level is finite, at least 1 and floored; bond is the caller's 0..1 fraction, finite, clamped to 0..1 and rounded to a whole percent. The old 12 px ExtraBold guard still matches the new row.
- **Test:** `scripts/test/test_card_pass1_round09.py` (3 tests) failed first, then passed; card plate, picture, look and UI contract guards green. Map copy byte-identical.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 10 - NOT MET veil recentred inside the wide art window

- **Fault / gap:** the veil lines were left-aligned 60 px wide at 6, 30 and 6, 46, sized for the old 60 x 56 art.
- **Fix:** both lines are now 84 px wide across the art window: `Tag` 84 x 16 at 6, 48 and `Where` 84 x 16 at 6, 64, centred text, both inside 6..90, 40..90. Veil still covers the whole 96 x 140 card at 45% transparency, ZIndex 7, lines ZIndex 8; the old 6, 30, 60 and 6, 46, 60 rows are gone.
- **Test:** `scripts/test/test_card_pass1_round10.py` (2 tests) failed first, then passed; card plate, picture, look and UI contract guards green. Map copy byte-identical.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 11 - static rarity shine line and banned finish guard

- **Fault / gap:** the new strip had no rarity shine cue, and nothing on the wider card guarded against the banned finishes.
- **Fix:** `SHINE` 84 x 1 at 6, 91; one static `Rarity shine` frame in the rank colour at 35% transparency, ZIndex 4, built once with no tween, loop or rotation. Round 11 test also guards no rainbow / halo / glow, no gold hex `f0c060` / `fromrgb(240, 192, 96)` / `fromrgb(232, 226, 214)`, one 8 px rounded frame shape, no frame change by rarity.
- **Test:** `scripts/test/test_card_pass1_round11.py` (3 tests) failed first, then passed; card plate, picture, look and UI contract guards green. Map copy byte-identical.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 12 - framed description tap page

- **Fault / gap:** the tap page was a plain dark panel with a bare pill; it did not match the new card frame.
- **Fix:** `CardArt.page` now draws the same stone frame (2 px `Page rim`, 1 px inner hairline), rank band down the left, solid title bar with her name in BuilderSansExtraBold, cloth-tinted ability pill, framed `Description box` (1 px `FRAME_RIM` edge) with the whole ability sentence wrapped, stat strip with gem / trade / rarity, and heritage only when present at 25% transparency. Exactly one `TextScaled = true` remains, in `text()`. Nil guard, opts default and child cleanup kept.
- **Test:** `scripts/test/test_card_pass1_round12.py` (3 tests) failed first, then passed; card plate, picture, look and UI contract guards green. Map copy byte-identical.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 13 - wider floating billboard cards

- **Fault / gap:** `GirlCompanions` drew the billboard at a hardcoded 2.6 x 3.9 (ratio 0.667), which did not follow the wider 96 x 140 card face.
- **Fix:** added `CARD_W_SCALE = 3.0` and `CARD_H_SCALE = CARD_W_SCALE * CardArt.H / CardArt.W` (3.0 x 4.375, ratio 0.686). `gui.Size` and the breathe loop use both constants; old 2.6 / 3.9 values removed. B toggle, one `CardArt.draw(holder` path and the `if not cardsOn then return` loop guard kept.
- **Test:** `scripts/test/test_card_pass1_round13.py` (2 tests) failed first, then passed; card plate, picture, look and UI contract guards green. Map copy `Client/GirlCompanions.luau` byte-identical.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 14 - CardArt.columns and collection grid at 96 x 140

- **Fault / gap:** the collection grid still called the read-only `HudLayout.cardColumns` with 72 x 130 cells, so wider cards would not fit or centre.
- **Fix:** added `CardArt.columns(width, gap)` (2 at 320 phone / 290 grid, 3 at 360, 4 at 480, 5 at 568; bad or unknown width returns 2, never less than 2, capped at 5). `GirlCardsClient` grid uses `CardArt.columns(gridW, HudLayout.CARD_GAP)`, `gridH` with `CardArt.H`, `CellSize` with `CardArt.W` / `CardArt.H`, and `HorizontalAlignment = Center`. HudLayout untouched.
- **Test:** `scripts/test/test_card_pass1_round14.py` (2 tests) failed first, then passed; card plate, picture, look and UI contract guards green. Map copies `Shared/CardArt.luau` and `Client/GirlCardsClient.luau` byte-identical.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 15 - party edge stack uses CardArt.W / CardArt.H

- **Fault / gap:** the party edge box and slots still read the read-only `HudLayout.CARD_W` / `CARD_H` (72 x 130), so the wider cards would overflow the edge stack.
- **Fix:** edge size is `CardArt.W + 4` by `CardArt.H + 4`; slot positions step by `CardArt.H + 10`; slot size is `CardArt.W` by `CardArt.H`. `GirlCardsClient` no longer reads `HudLayout.CARD_W` / `HudLayout.CARD_H`. Grid + edge draw paths, tap-to-swap invoke and edge title kept.
- **Test:** `scripts/test/test_card_pass1_round15.py` (2 tests) failed first, then passed; previous round + card plate, picture, look and UI contract guards green. Map copy byte-identical.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 16 - reveal cinematic box follows the card aspect

- **Fault / gap:** the reveal grew a fixed 150 x 225 box to 260 x 390 (old 0.667 narrow shape) with hardcoded step numbers 110 and 165.
- **Fix:** added `CINEMA_START_W = 150` and `CINEMA_FULL_W = 264`; the box starts at `150 x (150 * CardArt.H / CardArt.W)` (218.75 tall) and grows width to 264 with height `growWidth * CardArt.H / CardArt.W` (385 tall). Initial cinema card size uses 264 x CardArt ratio. Old fixed boxes and step numbers removed; timing, background fade, 3 s close and Space / tap skip kept.
- **Test:** `scripts/test/test_card_pass1_round16.py` (2 tests) failed first, then passed; previous round + card plate, picture, look and UI contract guards green. Map copy byte-identical.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 17 - guarded name measurement and title rule check

- **Fault / gap:** `getNameSize` called `TextService:GetTextSize` without pcall and measured the raw room name, so a text error or control characters could break sizing.
- **Fix:** sanitised the name with `string.gsub(tostring(name or ""), "%c+", " ")`, empty name falls back to `NAME_MIN`; measurement runs inside `pcall`; result must be a number in `NAME_MIN..NAME_SIZE` or it falls back to `NAME_MIN`; still measured against the 76 x 32 `NAME` row with the 16 / 14 / 13 list. Name label keeps BuilderSansBold, wrap, no truncation and `TextYAlignment.Center`; title rule check kept at 84 x 1 at 6, 37 in `FRAME_RIM`.
- **Test:** `scripts/test/test_card_pass1_round17.py` (2 tests) failed first, then passed; previous round + card plate, picture, look and UI contract guards green. Map copy byte-identical.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 18 - options and card field guards

- **Fault / gap:** a non-table `opts` or girl could crash `draw` / `page`; a non-string rarity, name or zone name could reach the labels as a table address.
- **Fix:** `opts = opts or {}` then non-table fallback `{}`; non-table girl returns nil in both `draw` and `page`; `rarityKey` falls back to `"Rough"`, `word` and `rank` use it; `displayName` and `zoneName` fall back to safe strings; name label measures and prints `displayName`; veil prints `zoneName`. Bond guard still clamps 0..1 and rounds to whole percent; level guard kept.
- **Test:** `scripts/test/test_card_pass1_round18.py` (3 tests) failed first, then passed; round 17, 12, 09 + card plate, picture, look and UI contract guards green. Map copy byte-identical.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 19 - art ids must be finite, whole and positive

- **Fault / gap:** `CardArt.artId` returned any truthy table value, so a fractional, negative, NaN or infinite id became a broken picture URL; `hasPicture` also checked the girl directly instead of the cleaned id.
- **Fix:** added `cleanArtId(value)`: `tonumber`, rejects nil, NaN, +/-infinity, `<= 0` and non-whole ids, returns 0 or the id. `artId(g)` returns 0 for a non-table girl and otherwise `cleanArtId(CardArt.ART[g.id])`; `usesArt` and `hasPicture` read `CardArt.artId(g) ~= 0`. All ART rows and PENDING list kept.
- **Test:** `scripts/test/test_card_pass1_round19.py` (3 tests) failed first, then passed; previous round + card plate, picture, look and UI contract guards green. Map copy byte-identical.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 20 - bad parent guard and final caller parity

- **Fault / gap:** `draw` and `page` called `parent:GetChildren()` before checking that `parent` was a real Instance, so a bad parent could crash; no single check tied every caller to the 96 x 140 face.
- **Fix:** both `CardArt.draw` and `CardArt.page` now return nil when `typeof(parent) ~= "Instance"`, in addition to the round 18 non-table girl and opts guards. Parity test checks both clients use `CardArt.W` / `CardArt.H`, `CardArt.columns`, the 150 -> 264 reveal aspect and the 3.0 x 4.375 billboard aspect, with no old 72 x 130, 2.6 x 3.9 or 150 x 225 numbers left; CardArt map copies are byte-identical and read-only HudLayout stays 72 x 130 in both copies.
- **Test:** `scripts/test/test_card_pass1_round20.py` (3 tests) failed first, then passed; all 20 round tests plus card plate, picture, look and UI contract guards green.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Pass 1 close-out - 20 of 20 rounds, TEST ONLY

- **Status:** pass 1 is complete on the repo side: 20 fresh rounds, 20 round tests, one source fix and one round commit each. **0 Studio Play frames, 0 rounds marked done.** Every round stays `TEST ONLY`; Studio Play is owed on TahaLaptop.
- **Commits:** R1 `f14b32cb`, R2 `1c4ecdc2`, R3 `6541bbf5`, R4 `c998b4fa`, R5 `0392fc70`, R6 `b32eee85`, R7 `bdae3a3b`, R8 `3e39ba08`, R9 `2684aa3e`, R10 `1d7a6c87`, R11 `4133395b`, R12 `38c8a7a9`, R13 `e45d2d07`, R14 `57f9961b`, R15 `bf007658`, R16 `99c5a581`, R17 `3f89b066`, R18 `e90d252c`, R19 `0b4cff6f`, R20 `20cbf1a3`; close-out commit on top.
- **Final card anatomy (96 x 140, ratio 0.686):** 2 px stone rim + 1 px inner hairline on one 8 px rounded shape (`FRAME_W = 2`); title bar 84 x 32 at 6, 6 with 1 px rule at 6, 37 and `NAME` 76 x 32 at 10, 6 (16 / 14 / 13 measured, wrapped, never cut, centred); art window 84 x 50 at 6, 40 with 1 px edge and 54 x 50 portrait stage at 15, 0; rarity strip 84 x 14 at 6, 91 with static 1 px rank shine line and 12 px BuilderSans word; band 3 x 128 at 6, 6; token 10 x 10 at 80, 40 (five rank shapes kept); text box 84 x 28 at 6, 106 with 1 px edge, ability short name at 10, 107 and `LV n - BOND p%` at 10, 121; centred `NOT MET` veil; framed description tap page; map and client callers on CardArt sizes: billboard 3.0 x 4.375, grid 2 / 3 / 4 / 5 columns with 96 x 140 cells centred, edge `CardArt.W + 4` by `CardArt.H + 4`, reveal 150 -> 264 wide on the card aspect.
- **Guard status:** only BuilderSans fonts, no TextScaled on card labels (one helper on the page), no UITextSizeConstraint, no gold / purple frame / rainbow / halo / glow / animated finish, no R15, no `Right Shoulder.Transform`, no `SAVE-LOCK.md` edit, Boofy's 13 read-only files untouched (`HudLayout` stays 72 x 130), no save, no publish.
- **Checks:** focused card suite `python3 -m unittest` on all 20 round modules + `test_card_plate`, `test_card_pictures`, `test_card_look_redesign`, `test_ui_contract` -> `Ran 111 tests ... OK (skipped=31)`. Stale earlier-round pins updated at close-out: R3 test reads the R17 `safe` / `candidate` GetTextSize call, R10 test reads the R18 `zoneName` veil value, R20 checks HudLayout 72 x 130 in both copies instead of byte parity (map copy has its own map patches). `docs/PROOF-LEDGER.md` has 20 card pass 1 rows with real hashes and `TEST ONLY`; `proof_ledger.py --check` clean. Map copies `CardArt`, `GirlCompanions`, `GirlCardsClient` byte-identical.
- **Synthetic proof files:** `captures/card-audit-pass1/card-face.svg`, `captures/card-audit-pass1/card-page.svg`, `captures/card-audit-pass1/README.md` - hand-built from the constants for shape review only. Not Studio Play frames.
- **Studio Play checklist owed (TahaLaptop, R6/C0 only):**
  1. Open the collection panel in Play: cards read wide 96 x 140 with a solid title bar and full name (long names wrap at 13 px, never cut), 2 px stone rim, 1 px inner hairline, framed 84 x 50 art window, fallback face not stretched (54 x 50 stage), uploaded pictures cropped over the face, rarity strip with 12 px word and 1 px static shine line, full-height rank band, 10 x 10 token at the art top right, framed text box with short ability name and `LV n - BOND p%`, centred `NOT MET` veil when unmet.
  2. Phone 320 wide: 2 columns centred with 6 px gaps, no card clipped; 360 -> 3, 480 -> 4, 568 -> 5; party edge stack fits the 96 x 140 cards; tapping an edge card swaps; tap a card opens the framed description page (rank band, title bar name, cloth pill, description box whole sentence, stat strip, heritage only when present).
  3. Floating billboard: 3.0 x 4.375 studs, keeps the wider card shape, trails behind the shoulder, breathes when met, B toggles cards, one draw path, no duplicate card.
  4. Reveal: chip opens it, grows 150 -> 264 wide on the card aspect (218.75 -> 385 tall), background fade, closes after 3 s or Space / tap skip.
  5. Edge cases: blank / long / odd-character names, bond 0 / 0.5 / 1 and out-of-range values, bad art id falls back to her drawn face, not-met veil, narrow 290 grid.
  6. Regression: R6/C0, no Right Shoulder.Transform, no R15, no gold / rainbow / halo / animated finish, no console errors, no save and no publish.
- **Pass 2 candidates:** broader card look QA from the Play frames (text fit at 12 px stat row, brightness of the stone rim and strip on the phone), then the next 20-round pass once pass 1 is visually confirmed.

