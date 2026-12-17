# CARD-LOOK-REDESIGN - card look pass 2 (job close-out)

**Status: TEST ONLY. 0 Studio Play frames.** No save, no publish. `SAVE-LOCK.md` was read only.
Boofy's 13 read-only files were not touched. The cloud build cannot open Roblox Studio, so the
real Studio Play picture on TahaLaptop is still owed; by Master's rule ("a pass with no picture
is a failed pass") this pass is open on the Play side until that picture exists.

## Research first

`docs/CARD-LOOK-RESEARCH.md` section 7 records the second read on 2026-12-17 with sources:

- Pokemon TCG anatomy: TCG Protectors, Zukan, MyDex TCG.
- Yu-Gi-Oh! anatomy: Out of Games, Zukan, Yugipedia.
- Roblox card and inventory games: Roblox UI/UX design, Roblox Omniskills `rbx-ui-inventory`,
  Roblox GUI Maker Pet Simulator shop, Andres Pisso card album UI, Anime Card Infinity.

What we took: read order top to bottom (name bar, art window, type/rarity strip, text box, stat
line); a framed art box with its own border; one frame shape for the set with rarity carried by
a strip, shape symbol and word; cards are objects in a binder sleeve, not loose tiles; tapping a
collectible opens a detail view with the card above its description.

## What changed

- `projects/hidden-gems-beta/src/shared/CardArt.luau` and map copy
  `projects/hidden-gems/Shared/CardArt.luau` (identical): four static picture-frame corner
  brackets (`Art corner`, neutral `FRAME_RIM` at 0.35 transparency) inside the 84 x 50 art
  window. Existing 96 x 140 frame, 2 px rim, title bar, art window, rarity strip, text box and
  stat row stay. Portrait art, the 22 uploaded picture ids and the drawn fallback face are
  untouched; one 8 px frame shape; no gold, purple frame, rainbow, halo or animated finish.
- `projects/hidden-gems-beta/src/client/GirlCardsClient.luau` and map copy
  `projects/hidden-gems/Client/GirlCardsClient.luau` (identical):
  - Tap a met card still leads with her and now flips open her detail panel: full card above
    `CardArt.page` with an 8 px gap inside a scrollable stone panel; header with CLOSE; tap
    outside, CLOSE and Escape close it; `layoutDetail` refits on viewport change.
  - `detailMetrics(viewW, viewH)`: at 320 x 568 panel 296 x 544, card 128 x 187, page 268 x 280
    (bond line 12.6 px tall, at or above the 12 px floor); at 720 x 1024 panel 420 x 700, card
    188 x 274, page 392 x 333. The card never goes under 96 x 140; page stays at least 267 px
    tall so the 0.045 page bond row stays at least 12 px.
  - Binder `Card mount` sleeve behind each grid card (96 x 140 card plus 2 px reveal each side;
    6 px grid gap leaves 2 px between mounts); the leading girl gets a 2 px cream rim, all other
    mounts keep the 1 px stone rim.
  - Collection page gradient `Binder depth`; hint reads "tap a card to flip".
- `projects/hidden-gems-beta/src/client/GirlCompanions.luau` and map copy
  `projects/hidden-gems/Client/GirlCompanions.luau` (identical): `local cardsOn = false`, so the
  floating companion card is hidden by default and B shows or hides it, as required.
- `scripts/test/test_card_pass1_round13.py`: stale pin updated from `local cardsOn = true` to
  `local cardsOn = false` to match the required hidden-by-default companion.
- `scripts/test/test_card_look_pass2.py` added: 12 tests for research sources/takeaways, BETA/map
  parity, portrait fallback untouched, subtle rarity/finish guard, flip panel wiring, binder
  mount and lead rim, hidden companion + B, 320/720 layout math and proof labelling.
- Proof files in `captures/card-look-redesign/` updated: `card-face.svg`, `card-page.svg`, new
  `card-detail.svg`, and `proof.md`. They are **synthetic mockups**, not Studio Play frames.

## Tests run

- `python3 -m unittest scripts/test/test_card_look_pass2.py` -> Ran 12 tests, OK.
- `python3 -m unittest discover -s scripts/test -p 'test_card*.py'` -> Ran 315 tests, OK
  (skipped=34: superseded v794 restore pins and Pillow-free render tests).
- `python3 -m unittest scripts/test/test_ui_contract.py` -> Ran 2 tests, OK.
- Full suite: Ran 4542 tests, OK (skipped=1863) on the rebased base with git safe.directory set for old commit lookup tests; after late lane merges the suite discovers 4559 tests, with focused guard tests and card suite 315 OK; README and progress.json mirror synced to 4559 via `scripts/maintain.py`; `proof_ledger.py --check`, `queue_check.py` clean.

## Still open (real proof owed on TahaLaptop)

1. Studio Play picture at 320 px: two columns of full 96 x 140 cards with binder mounts and
   2 px seams; lead rim readable but not gold; no HUD overlap, no clipped text.
2. Studio Play picture at 720 px: collection grid and detail panel clear of HUD; card above page
   with 8 px gap; readable page text; close paths work.
3. Tap-to-flip detail on a met girl: full card above description page; CLOSE, tap outside and
   Escape close; no Output errors.
4. Companion card hidden at spawn; B shows it; B hides it again.
5. Portrait fallback for a girl without a picture; all 22 uploaded pictures unchanged.
6. Rarity cues subtle and colour-blind readable (band + shape + word); no gold, purple frame,
   rainbow, halo or animated finish; one frame shape.
