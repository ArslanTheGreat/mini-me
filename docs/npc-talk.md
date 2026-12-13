# The NPC talk box

One box, one voice, short lines. The owner's rule: it must not cover the bag or the HUD.

## The two halves

| file | job |
|---|---|
| `src/server/NpcTalk.luau` | puts one `ProximityPrompt` on every person, one remote `HG_Talk`, one short line a role |
| `src/client/TalkBox.luau` | draws one box, replaces the line, closes itself after 5 s, hides while a panel is open |
| `src/shared/HudLayout.luau` | `talkBox(vp)`, `bagRect(vp, 260)`, `guideRect()`, `crosses(a, b)` |

A line is cut at 92 letters. The box is one frame with one name label and one line label; a new line
replaces the old one, so lines never stack.

## Where the box sits

`HudLayout.talkBox` puts the box in a band centred 8 px above the bottom bar. If that band would sit on the
bag panel (340 x 260, centred) or the guide card (566 x 96 at 12, 214), the box moves up above the guide
card instead. On a 360 px tall screen the bag leaves no band at all, so the box does not move: it hides
while a full panel is open (bag, gems, shop) and comes back when the panel closes.

Measured headless at three screens, in `scripts/test/test_talk_box.py`:

| screen | box | crossings with bar, top, banner, guide |
|---|---|---|
| 320 x 568 | 12, 420, 296 x 84 | 0 |
| 800 x 360 | 120, 122, 560 x 84 | 0 |
| 2554 x 1192 | 997, 984, 560 x 84 | 0 |

## What was measured (pass 146, one Play run)

The shopkeeper's own prompt was pressed from the client (`InputHoldBegin`, `InputHoldEnd`), 4.00 studs away:

```
box visible=true clear=true who='PERSON SHOPKEEPER'
line='Good ore buys good gear. Bring me a core and we will talk.' (58 letters)
box pixels: x=997 y=926 w=560 h=84 screen=2554x1192
```

Eleven people carry the prompt (`workspace.HG_TalkPrompts = 11`). No part is made, moved or deleted.
