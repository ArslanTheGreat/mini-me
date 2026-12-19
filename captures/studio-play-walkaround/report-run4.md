# Walk-around run 4 (non-mine, real Studio Play, TahaLaptop)

Place: Hidden Gems [BETA] `102583151469622`. No save, no publish. Studio edit was pushed with
`tools/deploy.py push` (4 files) and a fresh Play was started. Main BETA map mine is off limits.

## Fixed

1. **Mica Vale companion card (GirlCompanions.luau, BETA + map copy).** The lead floating card
   moved from `(3.2, 3.4, 4.4)` to `(8.4, 0.6, 4.4)` and is drawn at `LEAD_SCALE = 0.65` of the
   billboard size, so it sits lower right and smaller. It clears the FOLLOW THE BEAMS board at
   spawn (`w-spawn.jpg`) and the Lost Meridian portal near the portal (`w-portal.jpg`).
2. **Deep hall bright yellow cube (RusticLook.luau, BETA + map copy).** The cube was the brazier
   `Workspace.HG_RusticLook.Braziers` placed on the Landing2 stand spot `(4095, -81, 600)`; the
   character spawned inside its neon fire. Its target moved to the landing corner
   `(4103, -81, 604)`. Play read-back: bowl `(4103.0, -78.1, 604.0)`, fire `(4103.0, -77.5, 604.0)`.
3. **Two floating outline shapes (ToyPalette.luau and DeepWell.luau, BETA + map copy).** They were
   always-on-top Highlight rims from other districts showing through the deep hall walls:
   `ToyRim` (coral) on town shopfronts and the PlazaWellHead, and the DeepWell portal `Rim`
   (violet). Both now set `DepthMode = Enum.HighlightDepthMode.Occluded`. Play read-back: 8 `ToyRim`
   and the DeepWell portal `Rim` are Occluded. A gold outline at the very top edge of the deep hall
   frame is `VillageCavern.MineMouth.Rim` (mine mouth, off limits, not touched); creature `BibleRim`
   highlights stay AlwaysOnTop (they cover seams too, off limits, not touched).

## Frames (Play)

- `captures/studio-play-walkaround/run4/w-spawn.jpg`: spawn stand `4019.1, 3.6, 795.0`, board and
  card clear.
- `captures/studio-play-walkaround/run4/w-portal.jpg`: near portal `4016.1, 3.6, 815.9`, portal arch
  and card clear.
- `captures/studio-play-walkaround/run4/w-deep-hall.jpg`: deep hall `4095, -77, 600`, no yellow cube
  at the character, no floating outline shapes.

## Tests

`scripts/test/test_walkaround_run4.py` failed first (11 failures) then passed (7 tests OK): card
offset and scale, brazier target, ToyRim and DeepWell portal Rim Occluded, map copy parity, proof
frames present.

## Checks

Board tests, count mirror (7541), queue check, proof ledger check and focused tests listed in
`docs/BUCK-HANDOFF.md` and `BOARD-BUFFY.md`.
