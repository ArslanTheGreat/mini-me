# CARD-AUDIT-PASS2 - floating cards polish (layout, art, frame, readability, rarity shine), Pass 2

Pass 2 of the floating-cards lane, starting from current `main` after pass 1 close-out (`197dc9e4`).
Master's order of 17 Dec 2026: keep going with pass 2; polish cards; all passes stay TEST ONLY;
Studio Play checklist stays owed on TahaLaptop.

- **Proof level:** TEST ONLY. **0 Studio Play frames** in this pass. No save, no publish.
  `SAVE-LOCK.md` untouched. Boofy's 13 read-only files and other lanes' files untouched.
- **Pass 1 failures check:** the 7 card pinned tests the world lane reported red on merged main
  are checked on current `main`: all card pass 1 tests + `test_card_plate`, `test_card_pictures`,
  `test_card_look_redesign`, `test_ui_contract` pass (112 tests OK, 31 skipped). The pass 1
  close-out fixed those pins and that fix is on `main`; no pass 1 card failure remains.
- **Method:** 20 fresh rounds. Each round writes a failing test first, makes a real fix, runs the
  focused test to green, records the round here, adds a `docs/PROOF-LEDGER.md` row, posts a
  `FROM: BUCK` `claim holds;` heading in Central time, and pushes to `main`.

## Round 1 - text box divider rule

- **Fault / gap:** the ability row and the stat row sat in one plain box with no divider, so the lower text area read as a flat block.
- **Fix:** added `TEXT_RULE` 76 x 1 at 10, 120 in `FRAME_INK`, a 1 px divider between `ABILITY` (ends at 120) and `STAT` (starts at 121), ZIndex 4, inside the 84 x 28 text box. No text or pinned rect moved.
- **Test:** `scripts/test/test_card_pass2_round01.py` failed first, then passed; all pass 1 round tests and card plate / picture / look / UI contract guards green.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 2 - title bar top highlight

- **Fault / gap:** the solid title bar was flat, with no top light edge to match the 2 px stone rim.
- **Fix:** added `TITLE_HIGHLIGHT` 84 x 1 at 6, 6 in neutral stone `TITLE_HIGHLIGHT_INK #4E463E` at ZIndex 2, along the title bar top edge above the name. The 1 px rule at 6, 37 stays.
- **Test:** `scripts/test/test_card_pass2_round02.py` failed first, then passed; card plate / look / UI contract guards green.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 3 - frame foot line under the text box

- **Fault / gap:** the text box ended at 134 and the inner hairline at 138, leaving a blank strip at the bottom of the card.
- **Fix:** added `FRAME_FOOT` 84 x 1 at 6, 135 in `FRAME_INK`, ZIndex 2, directly under the text box and inside the inner frame, so the bottom edge reads as one closed frame.
- **Test:** `scripts/test/test_card_pass2_round03.py` failed first, then passed; card plate / look / UI contract guards green.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 4 - art window inset hairline

- **Fault / gap:** the art window had one dark 1 px outer stroke only, so pictures and the drawn fallback blended into the strip.
- **Fix:** added `ART_INSET` 80 x 46 at 2, 2 inside the 84 x 50 art window with a 1 px `FRAME_RIM` UIStroke (`Art inset`), transparent fill, ZIndex 3. This gives a double card-art border like a printed card frame, over both portrait and picture.
- **Test:** `scripts/test/test_card_pass2_round04.py` failed first, then passed; card plate / pictures / look / UI contract guards green.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 5 - rarity strip rank badge

- **Fault / gap:** the rarity strip showed only the word at left, leaving the right end empty and the rank letter hidden in the token tooltip only.
- **Fix:** added `RANK_BADGE` 14 x 14 at 72, 91 at ZIndex 5, a centred 12 px `BuilderSansBold` rank letter (`C`, `B`, `A`, `S`, `SS`) in the rank colour, right-aligned inside the strip with 4 px right pad and clearance after the longest word `LUSTROUS`. This matches attribute badges on printed cards.
- **Test:** `scripts/test/test_card_pass2_round05.py` failed first, then passed; card plate / look / UI contract guards green.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 6 - rarity strip short sheen

- **Fault / gap:** one 84 px shine line at the strip top was the only rarity foil cue, so high ranks did not feel more special.
- **Fix:** added `SHINE_TIP` 20 x 1 at 70, 104 in the rank colour with 0.55 transparency at ZIndex 4, a short static sheen line on the bottom right of the 14 px strip. The 1 px top shine at 0.35 stays and there is still no tween or animation. This gives a quiet foil corner without banned finishes.
- **Test:** `scripts/test/test_card_pass2_round06.py` failed first, then passed; card plate / look / UI contract guards green.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 7 - measured stat line for small screens

- **Fault / gap:** `LV 1 - BOND 100%` at 12 px ExtraBold is about 100 px wide in a 76 px stat label, so the bond number was cut off on every card at 100%.
- **Fix:** added `statText(level, bondPercent)` (also `CardArt.statText`): it measures the full `LV %d - BOND %d%%` line with `TextService:GetTextSize` inside `pcall` against `CardArt.STAT.w`; if it does not fit, it returns the compact `LV %d - %d%%` form (at most 11 chars for a one-digit level, 100% bond). Draw uses `playerStat`. The full format string is still in one place and pass 1 round 9 stays green.
- **Test:** `scripts/test/test_card_pass2_round07.py` failed first, then passed; pass 1 round 9 and card plate / look / UI contract guards green.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 8 - tap page bond bar and level line

- **Fault / gap:** the tap page showed gem, trade and rarity only; level and bond were readable only in the small card-face stat strip. On small screens the page had no clear bond readout.
- **Fix:** `CardArt.page` now applies the same finite and range guards as `draw`, then draws a `Bond track` 0.82 x 0.022 at 0.09, 0.86 in `RARITY_BAR_INK`, a `Bond fill` sized by `math.clamp(rawBond, 0, 1)` in rank colour, and a `Bond line` `LV %d - BOND %d%%` at 0.09, 0.888 in `BuilderSansBold` `PAPER`. Heritage moves from y 0.88 h 0.07 to y 0.94 h 0.05 so nothing overlaps. One `TextScaled = true` remains.
- **Test:** `scripts/test/test_card_pass2_round08.py` failed first, then passed; pass 1 rounds 9 and 12 and card plate / look / UI contract guards green.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 9 - title bar static stone gradient

- **Fault / gap:** even with the top highlight, the title bar fell off as a flat dark block against the 2 px rim.
- **Fix:** added a static `UIGradient` named `Title bevel` on the title bar, colour `ColorSequence` from neutral stone `#3A322C` to `#26211D`, rotation 90, parent `titleBar`. It is a quiet stone bevel, not an animated finish; no tween.
- **Test:** `scripts/test/test_card_pass2_round09.py` failed first, then passed; all 20 pass 1 round tests and card plate / pictures / look / UI contract guards green.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 10 - rarity strip bottom edge

- **Fault / gap:** the rarity strip had no bottom border, so the short sheen and rank badge floated at the strip edge.
- **Fix:** added `RARITY_EDGE` 84 x 1 at 6, 104 in `FRAME_INK` at ZIndex 2, full strip width along the bottom row; the rank-colour sheen at ZIndex 4 still sits over it.
- **Test:** `scripts/test/test_card_pass2_round10.py` failed first, then passed; pass 1 round 6 and card plate / look / UI contract guards green.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 11 - art window depth gradient

- **Fault / gap:** the art window was one flat `clothOf(g)` fill under the portrait, so the drawn fallback face and crest sat on a plain colour block.
- **Fix:** added a static `UIGradient` named `Art depth` parented to `art`, colour `ColorSequence.new(clothOf(g), INK)`, rotation 90. It deepens the art window toward the bottom while the portrait, crest and picture stay on top. No tween.
- **Test:** `scripts/test/test_card_pass2_round11.py` failed first, then passed; card plate / look / UI contract guards green.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 12 - name text stroke for small screens

- **Fault / gap:** white name letters on the dark title bar had no edge treatment, so thin stems looked soft on small phone screens.
- **Fix:** added `nameLabel.TextStrokeColor3 = TITLE_BAR_INK` and `TextStrokeTransparency = 0.6`; the name is still `BuilderSansBold` at the measured 16/14/13 px size, wrapped, never scaled.
- **Test:** `scripts/test/test_card_pass2_round12.py` failed first, then passed; card plate / look / UI contract guards green.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 13 - tap page ability pill border

- **Fault / gap:** the cloth-tinted ability pill on the tap page had no border, so it read as a soft blob next to the crisp framed description box.
- **Fix:** added a 1 px `UIStroke` named `Ability pill edge` in `rank.colour` on the pill, after its 0.5 corner. It ties the pill to the rank band and frame. One `TextScaled = true` remains.
- **Test:** `scripts/test/test_card_pass2_round13.py` failed first, then passed; pass 1 round 12 and card plate / look / UI contract guards green.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 14 - token medallion plate

- **Fault / gap:** the 10 px shape token sat straight on the art window with no badge behind it, unlike the attribute icons on printed cards.
- **Fix:** added `TOKEN_PLATE` 14 x 14 at 78, 38, centred on the token (both centres 85, 45), `TITLE_BAR_INK` fill, a full `UICorner` radius 1.0, and a 1 px `FRAME_RIM` UIStroke, ZIndex 3 under the ZIndex 4 token. The token shapes and rank colours are unchanged.
- **Test:** `scripts/test/test_card_pass2_round14.py` failed first, then passed; all 20 pass 1 round tests and card plate / pictures / look / UI contract guards green.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 15 - rarity strip static stone gradient

- **Fault / gap:** the rarity strip was a flat dark bar while the title bar got a stone bevel in round 9.
- **Fix:** added a static `UIGradient` named `Rarity bevel` on `rarityStrip`, colour `ColorSequence` from neutral `#201C19` to `#141210`, rotation 0, before the bottom edge. It is a quiet horizontal stone bevel, no tween.
- **Test:** `scripts/test/test_card_pass2_round15.py` failed first, then passed; pass 1 round 6 and card plate / look / UI contract guards green.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 16 - contrast pass for readable text

- **Fault / gap:** name and stat inks were readable but left contrast on the table for small phone screens: `PAPER #F5F1E6` on the title bar was about 13.6:1 and `LINE_INK #CEC6BA` on the text box about 10.9:1.
- **Fix:** brightened the neutral inks to `PAPER #FCF8EE` (252, 248, 238) and `LINE_INK #E0D9CE` (224, 217, 206); both stay neutral stone (range <= 24). Contrast now measures 14.44:1 for the name, 13.20:1 for the stat line, and every rank colour stays >= 6.37:1 on the rarity strip. Rank colours were not changed (pinned by `test_card_plate`).
- **Test:** `scripts/test/test_card_pass2_round16.py` failed first, then passed; all 20 pass 1 round tests and card plate / pictures / look / UI contract guards green.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 17 - art window floor shadow

- **Fault / gap:** the portrait and picture ran straight into the rarity strip with no grounded bottom edge.
- **Fix:** added `ART_FLOOR` 84 x 2 at 6, 88 in `FRAME_INK` at 0.35 transparency, ZIndex 3, over the last 2 px of the 84 x 50 art window. It grounds the art like a printed card art box; static, no tween.
- **Test:** `scripts/test/test_card_pass2_round17.py` failed first, then passed; card plate / pictures / look / UI contract guards green.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 18 - tap page title bar top highlight

- **Fault / gap:** the card face got a top bevel highlight in round 2 and a stone gradient in round 9, but the tap page title bar was still flat.
- **Fix:** added `Page title highlight` at scale 0.06, 0.04 size 0.88 x 0.005 in `TITLE_HIGHLIGHT_INK` at ZIndex 2 along the top of the page title bar, just above the heading at y 0.045. It matches the face highlight and adds no new text scaling.
- **Test:** `scripts/test/test_card_pass2_round18.py` failed first, then passed; pass 1 round 12 and card plate / look / UI contract guards green.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 19 - tap page stat strip border

- **Fault / gap:** the tap page stat strip was a flat dark bar with no border, unlike the framed description box above it.
- **Fix:** added a 1 px `FRAME_RIM` `UIStroke` named `Page stat strip edge` on `statStrip`, Border mode. Facts and bond visuals stay on top; one `TextScaled = true` remains.
- **Test:** `scripts/test/test_card_pass2_round19.py` failed first, then passed; pass 1 round 12 and card plate / look / UI contract guards green.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 20 - safe column gap guard and final polish guard

- **Fault / gap:** `CardArt.columns(width, gap)` accepted any `gap`: `NaN`, infinite or negative values (for example `-96`) could make `(w + g) / (CardArt.W + g)` divide by zero or go negative, and infinite width passed the old guard. A broken gap must fall back to 6 px like the grid default so the collection stays 2 / 3 / 4 / 5 columns and cards never overlap on small screens.
- **Fix:** kept the pinned `local g = tonumber(gap) or 6`; if NaN, infinite or `< 0`, set `g = 6`; the width guard keeps its pinned `w < 1` line and adds a separate `w == math.huge` return 2 (`-math.huge` already returns 2 from `w < 1`).
- **Test:** `scripts/test/test_card_pass2_round20.py` failed first, then passed. It also guards that all pass 2 polish elements are present, only one `TextScaled = true`, only one `Rarity shine`, no `rainbow`/`halo`/`glow`, and BETA/map copies are identical.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Pass 2 close-out

- **Done:** pass 2 of the floating-cards lane from current `main` after pass 1 close-out (`197dc9e4`).
  20 fresh polish rounds, each a failing test first (`test_card_pass2_round01..20.py`), a real fix
  in `CardArt.luau` + byte-identical map copy, a passing focused test, proof here, a
  `docs/PROOF-LEDGER.md` row with real round hash and `TEST ONLY`, a Central-time `FROM: BUCK`
  `claim holds;` heading in `BOARD-BUFFY.md`, a commit, merge of `origin/main` before push, and a
  push to `main`. No reset, no force-push.
- **Pass 1 failures check:** the 7 card pinned tests reported red by the world lane were already
  fixed by the pass 1 close-out and are green on current `main`; no pass 1 card test was weakened.
- **Round commits:** R1 `22b2e2f9`, R2 `c6c9e9bc`, R3 `e0000a44`, R4 `0d98b866`, R5 `d4448b56`,
  R6 `48dc4d1f`, R7 `e21081dd`, R8 `42303f97`, R9 `55638596`, R10 `d62f8373`, R11 `1b1354be`,
  R12 `eda8fa72`, R13 `f66bc76f`, R14 `04377b9d`, R15 `2da5ba50`, R16 `1c4f34e2`, R17 `54f083c1`,
  R18 `baa15c39`, R19 `140ccc09`, R20 `d1e5cf83`; close-out commit on top. Remote main moved to
  NPC pass 1 final proof (`b868e1fe`) during round 13; merge `5e1bbc4c` kept both sides. Earlier
  remote merges `4d0b9e98` (NPC pass 1 landing, `250830a7`) also kept both sides.
- **What pass 2 changed (polish only, TEST ONLY):**
  - **Layout balance and frame:** 1 px text-box divider at 10, 120 between ability and stat rows;
    frame foot line 84 x 1 at 6, 135; 1 px art inset hairline 80 x 46 at 2, 2 inside the art;
    art floor 84 x 2 at 6, 88 at 0.35 transparency; title bar top highlight 84 x 1 at 6, 6 plus
    static stone `Title bevel` gradient; rarity strip bottom edge 84 x 1 at 6, 104 plus static
    `Rarity bevel` gradient; art depth static gradient `clothOf(g)` to `INK`.
  - **Rarity shine and card-game feel:** right-side rank badge (`C`, `B`, `A`, `S`, `SS`) 14 x 14
    at 72, 91 in rank colour; short static `Rarity sheen` 20 x 1 at 70, 104 at 0.55 transparency;
    round dark `Token plate` medallion 14 x 14 at 78, 38 behind the 10 x 10 shape token; all
    static, no tween, no gold / purple frame / rainbow / halo / glow, one 8 px frame shape.
  - **Small-screen readability:** measured `statText` keeps `LV n - BOND p%` only when it fits
    `STAT.w`, otherwise uses compact `LV n - p%` (fits 100% bond in 76 px); brighter neutral inks
    `PAPER #FCF8EE` (14.44:1 on title bar) and `LINE_INK #E0D9CE` (13.20:1 on text box); dark
    name text stroke at 0.6 transparency; `CardArt.columns(width, gap)` sanitises NaN / infinite /
    negative gap to 6 px and rejects infinite width.
  - **Tap page:** bond bar (`Bond track` 0.82 x 0.022 at 0.09, 0.86, `Bond fill` clamped raw bond
    in rank colour) plus `Bond line` `LV n - BOND p%` at 0.09, 0.888; heritage moved to y 0.94
    h 0.05; 1 px rank-colour `Ability pill edge`; `Page title highlight` at 0.06, 0.04 size
    0.88 x 0.005; 1 px `FRAME_RIM` `Page stat strip edge`. One `TextScaled = true` remains in the
    page `text()` helper.
- **Checks:** all 20 pass 2 round tests + all 20 pass 1 round tests + `test_card_plate`,
  `test_card_pictures`, `test_card_look_redesign`, `test_ui_contract`,
  `test_card_ui_rules_captures` -> `Ran 136 tests ... OK (skipped=31)`. BETA and map copies of
  `CardArt.luau` are byte-identical. `proof_ledger.py --check` clean; mirror and source/content
  digest synced with `maintain.py --ack-source --write --tests 3966` after merge of current
  `origin/main`; merged test count is 3966 by `unittest` discovery loader (after NPC pass 2
  rounds 03-05 and world pass 2 rounds 02-03). The full discovery run did not finish inside the
  cloud VM 300 s command limit; focused card suite 136 OK (skipped=31) and
  `maintain.py --check --tests 3966` are the gate evidence for this close-out.
- **Lock / rules:** `SAVE-LOCK.md` never edited. Boofy's 13 read-only files untouched
  (`HudLayout` stays 72 x 130). Other lanes' files and tests untouched. No save, no publish.
  R6/C0 only, never `Right Shoulder.Transform`, no R15. All 20 rounds `TEST ONLY`, **0 Studio
  Play frames**, 0 rounds marked done.

### Owed Studio Play checklist (TahaLaptop, after pass 2; TEST ONLY until then)

1. Open the place in Studio Play on TahaLaptop (R6/C0 only) and check zero console errors.
2. Collection at 320 / 360 / 480 / 568 widths: 96 x 140 cards, 2 / 3 / 4 / 5 centred columns,
   no overlap, text not cut; at 100% bond the stat row shows the compact `LV n - p%` form whole.
3. Card face polish: title top highlight + stone bevel, text-box divider between ability and stat,
   frame foot line, art inset hairline, art depth and floor line, token medallion plate, rarity
   rank badge C / B / A / S / SS, short sheen + strip bottom edge, name stroke; static only.
4. Tap page polish: bond bar and `LV n - BOND p%` line, ability pill border, page title highlight,
   stat strip border, heritage at y 0.94 with no overlap; sentence still readable at phone size.
5. All five rarities: rank colours, token shapes, word and badge; contrast passes on phone.
6. Party edge, companion billboard 3.0 x 4.375 with B toggle, reveal 150 -> 264 on card aspect
   with 3 s / Space / tap close; long / odd names, bad art id fallback, NOT MET veil.
7. Take Play frames and record them before any round is marked done. No save, no publish.
