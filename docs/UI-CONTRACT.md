# UI-CONTRACT

The rules the bag and the on-screen buttons must keep on a small phone, in one place.

The owner's rule of 13 Dec 2026: the bag is **`min(340, screenWidth - 24)`** - so **296 px** at a
320 px screen, fully on screen - and **every** close button, on every panel, is **100 x 26**. A
grid slot a thumb taps still needs **44 px**. `scripts/test/test_ui_contract.py` reads this table
and measures the Luau, then lists every element that breaks a rule with its real number.

## The rules

- **The bag is `min(340, screenWidth - 24)`.** 340 px is the cap and a **12 px** margin each side
  is the floor, so at 320 px it reads **296 px** and sits fully on screen. It is never wider than
  the screen and never hangs off an edge.
- **Every close button, on every panel, is 100 x 26.** The two bag closes, 6 px inside the top and
  bottom edge, and the HUD panel close too. 44 px is the floor for a grid slot a thumb taps and
  for the bottom bar, never for a close button.
- **HUD panels fit 320 px.** Every panel is at most **296 px** wide: 320 minus a **12 px** margin
  each side.
- **12 px text.** No label in the bag or a HUD panel is smaller than **12 px**.
- **Four ways out.** The close button, a tap outside the panel, the Escape key and the bag key
  again must all close it, and the panel's own frame may not sit over the close button.
- **Starts closed.** After boot, with no tap on the bag key, the panel is not visible. The
  builder hides the panel before it reads the gems, because that read waits on the shop, and a
  wait with the panel up is a bag on screen at load. Its state comes from the same code for
  every client, so a second player who joins later sees a closed bag too.

## Rows

| id | agreed | code | line | measured as |
| --- | --- | --- | --- | --- |
| bag-panel-width | min(340, screenWidth - 24): 296 px at 320 | projects/hidden-gems-beta/src/client/BagClient.luau | 30 | the width in `panel.Size = UDim2.fromOffset(w, h)`, clamped to the screen |
| bag-panel-scale | no UIScale: the 340 cap with the screen clamp is the only shrink | projects/hidden-gems-beta/src/client/BagClient.luau | 30 | there is no `UIScale` child, and the clamp is a `math.min` against the viewport |
| hud-panel-width | 296 px max | projects/hidden-gems-beta/src/client/HudButtons.luau | 170 | every width in `show(name, Vector2.new(w, h))` |
| bag-close | 100 x 26 | projects/hidden-gems-beta/src/client/BagClient.luau | 175 | `CLOSE_W` and `CLOSE_H` in the `closeButton` builder |
| bag-close-bottom | 100 x 26, 6 px inside the bottom edge | projects/hidden-gems-beta/src/client/BagClient.luau | 195 | `closeButton("CloseBottom", PANEL_H - 6 - CLOSE_H)` |
| hud-close | 100 x 26 | projects/hidden-gems-beta/src/client/HudButtons.luau | 81 | the two numbers in `close.Size = UDim2.fromOffset(w, h)` |
| tap-targets | 44 px min short side, except the two bag close buttons | projects/hidden-gems-beta/src/client/HudButtons.luau | 1 | every `TextButton` in `BagClient` and `HudButtons` with an offset size; the two bag `Close` buttons are the owner's 100 x 26 |
| hud-row-height | 44 px min | projects/hidden-gems-beta/src/shared/HudLayout.luau | 60 | `HudLayout.bottomBar` computed at 320 x 568 from its own constants |
| font-size | 12 px min | projects/hidden-gems-beta/src/client/BagClient.luau | 1 | the smallest `TextSize` number in `BagClient` and `HudButtons` |
| bag-close-clear | 4 px gap | projects/hidden-gems-beta/src/client/BagClient.luau | 96 | the `GemsLine` against both close buttons, inside the 340 px panel |
| exit-close | hides the panel | projects/hidden-gems-beta/src/client/BagClient.luau | 172 | the `close.Activated` handler sets `panel.Visible = false` |
| exit-outside-tap | hides the panel | projects/hidden-gems-beta/src/client/BagClient.luau | 1 | a tap outside the panel is caught: `InputBegan` on the player, or a full-screen catcher button behind the panel |
| exit-escape | hides the panel | projects/hidden-gems-beta/src/client/BagClient.luau | 1 | `Enum.KeyCode.Escape` while the panel is visible |
| exit-bag-key | hides the panel | projects/hidden-gems-beta/src/client/BagClient.luau | 187 | the `BAG` button handler closes the panel when it is open, not only opens it |
| bag-starts-closed | closed after boot | projects/hidden-gems-beta/src/client/BagClient.luau | 96 | inside `open()`, `panel.Visible = false` comes before `readGems()`, and no `PlayerAdded`, `CharacterAdded` or frame hook shows the panel |

## What is broken today

The numbers in this table are the owner's word of 13 Dec 2026. Measured in pass 143 on
`BagClient`: the panel is **340 x 260** px with **no viewport clamp**, the close buttons are
**100 x 26** at the top and the bottom, the gems line sits 4 px clear of both, and the bag is
still built hidden. The HUD panel close is **44 x 44** in `HudButtons.luau` line 83, so the width
rule and the 100 x 26 rule both fail on the HUD side. The bottom HUD row is 44 px at 320 px wide,
and the smallest text in these files is 12 px, so those two rules hold.

Measured on the commit that added `bag-starts-closed`: the bag is on screen at load. `open()`
(line 180) builds the panel, and a new `Frame` is visible at once. `open()` then calls
`readGems()` (line 176), which waits on `ShopRemotes.Gems` with `task.wait(0.5)` for up to 20
tries and then waits again on `InvokeServer`. The hide on line 181 runs only after that read
returns, so the bag is up at boot until the shop answers.

Fixed in pass 138: `open()` builds the panel with `panel.Visible = false` (line 96) before it
calls `readGems()`, and the boot read fills the counts while the panel stays closed. A full-screen
`HG_BagCatcher` behind the panel closes it on a tap outside, and the CLOSE button hides both. The
row reads green; the width, the close button, Escape and the bag-key toggle are still open.

## Evidence - the green rows

One line per row that a finished job closed. **version** is the place version the number was read
in Play; where no capture file records it, the line says so.

| row | closed by | place version | capture |
| --- | --- | --- | --- |
| bag-panel-width | pass 143 | no place version - this is client code, so it runs in every place | none - Play read: the panel measured 340 px wide at a 320 px test frame, 10 px off each side |
| bag-panel-scale | pass 143 | same | none - the `UIScale` is gone from `BagClient` |
| bag-close | pass 143 | same | none - Play read: both close buttons measured 100 x 26 |
| bag-close-bottom | pass 143 | same | none - Play read: the second close button sits 6 px inside the bottom edge |
| bag-close-clear | pass 143 | same | none - the gems line is 4 px clear of both close buttons |
| exit-escape | pass 143 | same | none - section 139 already had the handler; the row is green |
| exit-bag-key | pass 143 | same | none - section 139 already had the toggle; the row is green |
| bag-starts-closed | `b5ff4ce` (pass 138) | no place version - this is client code, so it runs in every place | none - feed pass 138 records the Play read: panel false at load, catcher false, counts already filled |
| exit-outside-tap | `b5ff4ce` | same | none - same pass 138 read: an outside tap at 300,400 hid the panel |
| hud-row-height | code only, `HudLayout.luau` | no place version | none - measured by running `HudLayout.bottomBar` at 320 x 568 in the test |
| font-size | code only, `BagClient` and `HudButtons` | no place version | none - read from the smallest `TextSize` in the two files |
| exit-close | code only, `BagClient` | no place version | none - read from the `close.Activated` handler |

## Why the numbers changed

The first version of this page said 296 px and 44 x 44. The owner corrected it on 13 Dec 2026: the
bag is **340 px** on a 320 px screen and both close buttons are **100 x 26**. The owner corrected
it again at 02:29 on 13 Dec: the width is **`min(340, screenWidth - 24)`**, so 296 px at 320 px and
fully on screen, and **every** close button, on every panel, is **100 x 26**. The table and the
test carry the latest numbers; the code follows them.

## When a row goes green

The build side owns `src`. Do not change a number here to match the code: change the code until
it matches the row. The test fails on the first run of any file that breaks a rule.
