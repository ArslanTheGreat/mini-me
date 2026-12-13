# UI-CONTRACT

The rules the bag and the on-screen buttons must keep on a small phone, in one place.

A real screenshot at **320 px** wide shows the bag hanging **10 px off each side**, with a
**100 x 26** close button. A thumb needs **44 px**. The owner also says the close is sometimes
blocked. `scripts/test/test_ui_contract.py` reads this table and measures the Luau, then lists
every element that breaks a rule with its real number.

## The rules

- **Fit 320 px.** A panel may be at most **296 px** wide: 320 minus a **12 px** margin each side.
- **Scale, do not fix.** Under **400 px** the panel must shrink through a `UIScale`, so the same
  numbers work on a 320 px phone and a tablet.
- **44 px touch.** Every tap target is at least **44 x 44** px on its short side.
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
| bag-panel-width | 296 px max | projects/hidden-gems-beta/src/client/BagClient.luau | 72 | the width in `panel.Size = UDim2.fromOffset(w, h)` |
| bag-panel-scale | UIScale under 400 px | projects/hidden-gems-beta/src/client/BagClient.luau | 72 | a `UIScale` child whose `Scale` is set from the viewport when the width is under 400 |
| hud-panel-width | 296 px max | projects/hidden-gems-beta/src/client/HudButtons.luau | 170 | every width in `show(name, Vector2.new(w, h))` |
| bag-close | 44 x 44 min | projects/hidden-gems-beta/src/client/BagClient.luau | 162 | the two numbers in `close.Size = UDim2.fromOffset(w, h)` |
| hud-close | 44 x 44 min | projects/hidden-gems-beta/src/client/HudButtons.luau | 81 | the two numbers in `close.Size = UDim2.fromOffset(w, h)` |
| tap-targets | 44 px min short side | projects/hidden-gems-beta/src/client/HudButtons.luau | 1 | every `TextButton` in `BagClient` and `HudButtons` with an offset size; a `UDim2.new` height is read as the short side |
| hud-row-height | 44 px min | projects/hidden-gems-beta/src/shared/HudLayout.luau | 60 | `HudLayout.bottomBar` computed at 320 x 568 from its own constants |
| font-size | 12 px min | projects/hidden-gems-beta/src/client/BagClient.luau | 1 | the smallest `TextSize` number in `BagClient` and `HudButtons` |
| bag-close-clear | 4 px gap | projects/hidden-gems-beta/src/client/BagClient.luau | 96 | the `GemsLine` bottom against the close button top, inside the 284 px panel |
| exit-close | hides the panel | projects/hidden-gems-beta/src/client/BagClient.luau | 172 | the `close.Activated` handler sets `panel.Visible = false` |
| exit-outside-tap | hides the panel | projects/hidden-gems-beta/src/client/BagClient.luau | 1 | a tap outside the panel is caught: `InputBegan` on the player, or a full-screen catcher button behind the panel |
| exit-escape | hides the panel | projects/hidden-gems-beta/src/client/BagClient.luau | 1 | `Enum.KeyCode.Escape` while the panel is visible |
| exit-bag-key | hides the panel | projects/hidden-gems-beta/src/client/BagClient.luau | 187 | the `BAG` button handler closes the panel when it is open, not only opens it |
| bag-starts-closed | closed after boot | projects/hidden-gems-beta/src/client/BagClient.luau | 96 | inside `open()`, `panel.Visible = false` comes before `readGems()`, and no `PlayerAdded`, `CharacterAdded` or frame hook shows the panel |

## What is broken today

Measured on the commit that added this file: the bag is 340 px and hangs 10 px off each side of
a 320 px screen; the bag and HUD close buttons are 100 x 26; three of the four ways out are
missing, and the bag key only opens; `GemsLine` overlaps the close button by 16 px. The bottom
HUD row is 44 px at 320 px wide, and the smallest text in these files is 12 px, so those two
rules hold.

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
| bag-starts-closed | `b5ff4ce` (pass 138) | no place version - this is client code, so it runs in every place | none - feed pass 138 records the Play read: panel false at load, catcher false, counts already filled |
| exit-outside-tap | `b5ff4ce` | same | none - same pass 138 read: an outside tap at 300,400 hid the panel |
| hud-row-height | code only, `HudLayout.luau` | no place version | none - measured by running `HudLayout.bottomBar` at 320 x 568 in the test |
| font-size | code only, `BagClient` and `HudButtons` | no place version | none - read from the smallest `TextSize` in the two files |
| exit-close | code only, `BagClient` | no place version | none - read from the `close.Activated` handler |

## Why nine rows fail, and why that is not a break

**Nine of the fourteen rows fail today on purpose** - `bag-panel-width`, `bag-panel-scale`,
`hud-panel-width`, `bag-close`, `hud-close`, `tap-targets`, `bag-close-clear`, `exit-escape` and
`exit-bag-key`. The build side owns `src`, and it still carries the old numbers: a 340 px panel with
no `UIScale`, 100 x 26 close buttons, no Escape handler, and a bag key that only opens. The red test
is the work list, not a regression: it goes green when the code changes, never by editing this table.

## When a row goes green

The build side owns `src`. Do not change a number here to match the code: change the code until
it matches the row. The test fails on the first run of any file that breaks a rule.
