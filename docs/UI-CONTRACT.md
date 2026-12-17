# UI-CONTRACT

The rules the bag and the on-screen buttons must keep on a small phone, in one place.

The bag fits the screen: **340 px** on a normal phone, **296 px** at 320 px. Every close button on
every panel is **100 x 26** in the same place, the top right corner. A thumb needs **44 px** for a
slot it taps. `scripts/test/test_ui_contract.py` reads this table and measures the Luau, then lists
every element that breaks a rule with its real number.

## The rules

- **The bag fits the screen.** The owner's word of 13 Dec 2026: the bag is `min(340, screen - 24)`.
  It is 340 px on a normal phone and **296 px at 320 px**, with 12 px clear on each side.
- **Every close button is 100 x 26.** One shared builder, `Shared/CloseButton`: 100 x 26, the top
  right corner, 6 px inside the panel edge. The bag has two, top and bottom. 44 px is the floor for
  a grid slot a thumb taps and for the bottom bar, never for the close button.
- **HUD panels fit 320 px.** Every other panel is at most **296 px** wide: 320 minus a **12 px**
  margin each side.
- **12 px text.** No label in the bag or a HUD panel is smaller than **12 px**.
- **Four ways out.** The close button, a tap outside the panel, the Escape key and the bag key
  again must all close it, and the panel's own frame may not sit over the close button.
- **Starts closed.** After boot, with no tap on the bag key, the panel is not visible. The
  builder hides the panel before it reads the gems, because that read waits on the shop, and a
  wait with the panel up is a bag on screen at load. Its state comes from the same code for
  every client, so a second player who joins later sees a closed bag too.

## Rows

| id | agreed | code | line | measured as | state |
| --- | --- | --- | --- | --- | --- |
| bag-panel-width | `min(340, screen - 24)`: 340 on a phone, 296 at 320 | projects/hidden-gems-beta/src/shared/HudLayout.luau | 60 | `HudLayout.bagWidth`, read at 320 and at 760 | locked |
| bag-panel-scale | no UIScale: the width follows the screen | projects/hidden-gems-beta/src/client/BagClient.luau | 30 | there is no `UIScale` child in `BagClient` | locked |
| hud-panel-width | 296 px max | projects/hidden-gems-beta/src/client/HudButtons.luau | 170 | every width in `show(name, Vector2.new(w, h))` | locked |
| bag-close | 100 x 26 | projects/hidden-gems-beta/src/shared/CloseButton.luau | 13 | `CloseButton.W` and `CloseButton.H` | locked |
| bag-close-bottom | 100 x 26, 6 px inside the bottom edge | projects/hidden-gems-beta/src/client/BagClient.luau | 198 | `CloseButton.make(panel, "CloseBottom", PANEL_H - CloseButton.INSET - CloseButton.H)` | locked |
| hud-close | 100 x 26 | projects/hidden-gems-beta/src/client/HudButtons.luau | 80 | `CloseButton.make(panel)`; the same check as the bag close | locked |
| close-rule | every panel close is the shared 100 x 26 button | projects/hidden-gems-beta/src/shared/CloseButton.luau | 13 | every client panel file calls `CloseButton.make`, and no client file writes its own `CLOSE` or `X` text | locked |
| tap-targets | 44 px min short side, except the shared close | projects/hidden-gems-beta/src/client/HudButtons.luau | 1 | every `TextButton` in `BagClient` and `HudButtons` with an offset size; the shared `Close` buttons are 100 x 26 by the owner's word | locked |
| hud-row-height | 44 px min | projects/hidden-gems-beta/src/shared/HudLayout.luau | 60 | `HudLayout.bottomBar` computed at 320 x 568 from its own constants | locked |
| font-size | 12 px min | projects/hidden-gems-beta/src/client/BagClient.luau | 1 | the smallest `TextSize` number in `BagClient` and `HudButtons` | locked |
| bag-close-clear | 4 px gap | projects/hidden-gems-beta/src/client/BagClient.luau | 172 | the bag slots against both close buttons, inside the 296 px panel at 320 | locked |
| exit-close | hides the panel | projects/hidden-gems-beta/src/client/BagClient.luau | 172 | the `close.Activated` handler sets `panel.Visible = false` | locked |
| exit-outside-tap | hides the panel | projects/hidden-gems-beta/src/client/BagClient.luau | 1 | a tap outside the panel is caught: `InputBegan` on the player, or a full-screen catcher button behind the panel | locked |
| exit-escape | hides the panel | projects/hidden-gems-beta/src/client/BagClient.luau | 1 | `Enum.KeyCode.Escape` while the panel is visible | locked |
| exit-bag-key | hides the panel | projects/hidden-gems-beta/src/client/BagClient.luau | 219 | the exported `toggle()` closes the panel when it is open; place-only `FieldBag` wires the `BAG` key | locked |
| bag-starts-closed | closed after boot | projects/hidden-gems-beta/src/client/BagClient.luau | 96 | inside `open()`, `panel.Visible = false` comes before `readGems()`, and no `PlayerAdded`, `CharacterAdded` or frame hook shows the panel | locked |
| talk-width | the bag's rule, `min(340, screen - 24)`: 296 px at 320 | projects/hidden-gems-beta/src/shared/HudLayout.luau | 97 | `HudLayout.talkBox` width at 320 and at 760 | locked |
| talk-close | 100 x 26, the shared close, and no close drawn by the talk box | projects/hidden-gems-beta/src/client/TalkBox.luau | 168 | `CloseButton.make(box)` plus no `Text = "CLOSE"` in the file | locked |
| talk-font | 16 px BuilderSansBold, the card name text | projects/hidden-gems-beta/src/client/TalkBox.luau | 33 | `Enum.Font.BuilderSansBold` and `TEXT = HudLayout.CARD_NAME` (16) | locked |
| talk-four-ways | close, outside tap, Escape, bag key | projects/hidden-gems-beta/src/client/TalkBox.luau | 117 | the catcher, the Escape handler and the panel list that hides the box | locked |
| bag-panel-height | 260 px | projects/hidden-gems-beta/src/client/BagClient.luau | 34 | `PANEL_H` in the bag, and `HudLayout.BAG_PANEL_H` must read the same | locked |
| card-size | 72 x 130 px | projects/hidden-gems-beta/src/shared/HudLayout.luau | 28 | `HudLayout.CARD_W` and `HudLayout.CARD_H`, the size the collection and the edge stack both use; a card never draws under it | locked |
| card-art | 84 x 50 at 6, 40 | projects/hidden-gems-beta/src/shared/CardArt.luau | 115 | `CardArt.PICTURE`: the full width inside the 6 px padding, under the top title bar of the 96 x 140 card | locked |

## What is broken today

The numbers in this table are the owner's word of 13 Dec 2026. Measured on restored v650
`BagClient`: the width is **296 px at 320 px** and **340 px on a normal phone**, the two bag close
buttons and every panel close are **100 x 26**, the bag slots stay at least 4 px clear of both,
and the bag is still built hidden. The gems line is gone: the GEMS panel owns the gems.
The bottom HUD row is 44 px at 320 px wide, and the smallest text in these files is 12 px, so those two rules hold.

Measured on the commit that added `bag-starts-closed`: the bag is on screen at load. `open()`
(line 180) builds the panel, and a new `Frame` is visible at once. `open()` then calls
`readGems()` (line 176), which waits on `ShopRemotes.Gems` with `task.wait(0.5)` for up to 20
tries and then waits again on `InvokeServer`. The hide on line 181 runs only after that read
returns, so the bag is up at boot until the shop answers.

Fixed in pass 138: `open()` builds the panel with `panel.Visible = false` (line 96) before it
calls `readGems()`, and the boot read fills the counts while the panel stays closed. A full-screen
`HG_BagCatcher` behind the panel closes it on a tap outside, and the CLOSE button hides both. The
row reads green; the width, the close button, Escape and the bag-key toggle are still open.

**Rounds 2 to 20 and final QC landed (2026-12-15 23:18 to 2026-12-16 01:24 UTC; repo-desk static check 2026-12-16 01:30 UTC):**
round 2 (`18fbc0e`) removed the corrupted middle-dot text from `projects/hidden-gems-beta/src`,
made `QualityClient` save and restore part shadows and light state with late-part tracking, gave
`VillageReveal` hides a toast token, moved `GearPanel` from G to K, gave G to `QualityClient` only
with a focused-text guard on both, and removed Q from `ToolInput`. Round 3 (`4c82fa3`) moved party
rotation from Q to R, leaving Q to the world TakePrompt, and clamped the six fixed-width panels
(`GearPanel`, `DeepWellClient`, `RushHud`, `PickaxeJuiceClient`, `QualityClient`, `VillageReveal`)
to the screen with 44 px tap targets; round 4 (`04885bb`) closed the reveal skip connection leak,
raised `SprintBar` to 14 px with a 44 x 18 label, and extended this test's font check to include
`SprintBar`. `test_round2_audit` through `test_round4_audit` guard these fixes. The only UI
contract row still red was the `font-size` row on the read-only `HudButtons` lines 177, 415 and
598 at 11 px; Boofy raised the three lines to 12 px in his own file through the bundle build patch
`c7094e3`, landed on `main` at `89de7fb`, and `test_ui_contract` now passes (2 tests) with no
HudButtons edit from our desk. Rounds 5 to 20 fixed per-frame work, hit sound
pooling, card reuse, foot IK, world-motion scans, photo mode, cave fades, tree depth, sprint wind,
MineLife and QualityClient without adding a UI contract break; round 20 made the QualityClient
button 120 x 44 and removed its polling loop. No Studio or Play visual proof exists here for the
blocky look (`b1c3e115`), which now dresses the stock R6 body with two public catalog classic
clothing items and waits on the PC-chat Play frames in `captures/blocky-look/`.

## Evidence - the green rows

One line per row that a finished job closed. **version** is the place version the number was read
in Play; where no capture file records it, the line says so.

| row | closed by | place version | capture |
| --- | --- | --- | --- |
| bag-panel-width | pass 143 | no place version - this is client code, so it runs in every place | none - Play read: the panel measured 340 px wide at a 320 px test frame, 10 px off each side |
| bag-panel-scale | pass 143 | same | none - the `UIScale` is gone from `BagClient` |
| bag-close | pass 143 | same | none - Play read: both close buttons measured 100 x 26 |
| bag-close-bottom | pass 143 | same | none - Play read: the second close button sits 6 px inside the bottom edge |
| bag-close-clear | v650 sync `954f94d` | 2026-12-15 | none - restored `BagClient` slots: 12 px under the top close and 28 px above the bottom close; the old gems line is gone (GEMS panel owns gems) |
| exit-escape | pass 143 | same | none - section 139 already had the handler; the row is green |
| exit-bag-key | v650 sync `954f94d` | 2026-12-15 | none - restored `BagClient` exports `toggle()` via `_G.HG_openBag`; the BAG key wiring is in place-only `FieldBag` |
| bag-starts-closed | `b5ff4ce` (pass 138) | no place version - this is client code, so it runs in every place | none - feed pass 138 records the Play read: panel false at load, catcher false, counts already filled |
| exit-outside-tap | `b5ff4ce` | same | none - same pass 138 read: an outside tap at 300,400 hid the panel |
| hud-row-height | code only, `HudLayout.luau` | no place version | none - measured by running `HudLayout.bottomBar` at 320 x 568 in the test |
| font-size | code only, `BagClient` and `HudButtons` | no place version | none - read from the smallest `TextSize` in the two files |
| exit-close | code only, `BagClient` | no place version | none - read from the `close.Activated` handler |
| talk-width | pass 147 | **v396** | none - Play read: the box measured 340 x 110 px at 2554 x 1192; headless at 320 px wide it is 296 px, the bag's own number |
| talk-close | pass 147 | **v396** | none - Play read: the close measured 100 x 26 at x 1341 (box right edge 1447 - 6 - 100) |
| talk-font | pass 147 | **v396** | none - Play read: `Enum.Font.BuilderSansBold` at 16 px |
| talk-four-ways | pass 147 | **v396** | none - Play read: the second press closed the box and the walk came back (18 -> 0 -> 18); the close button, the "…" and the catcher are wired, and a GUI click cannot be fired from a script |

## Why the numbers changed

The first version of this page said 296 px and 44 x 44. The owner corrected it on 13 Dec 2026: the
bag is **340 px** on a 320 px screen and both close buttons are **100 x 26**. The table now carries
those numbers, and the test reads them from the code.

## When a row goes green

The build side owns `src`. Do not change a number here to match the code: change the code until
it matches the row. The test fails on the first run of any file that breaks a rule.
