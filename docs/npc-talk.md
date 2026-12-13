# The NPC talk box

One box, one voice, short lines. The owner's rules: no wall of text, phone width first, and the box must
follow `docs/UI-CONTRACT.md` the way the bag does.

## The two halves

| file | job |
|---|---|
| `src/server/NpcTalk.luau` | one `ProximityPrompt` on every person, one remote `HG_Talk`, one to three short lines a role |
| `src/client/TalkBox.luau` | draws the one box, stops the walk, the four ways out |
| `src/shared/HudLayout.luau` | `talkBox(vp)`, `bagRect(vp, 260)`, `guideRect()`, `crosses(a, b)` |
| `src/shared/CloseButton.luau` | the one close button, 100 x 26, top right, 6 px inside |

## The rules, and the number for each

| rule | value | why |
|---|---|---|
| width | `min(340, screen - 24)`: **340 px** on a normal screen, **296 px at 320** | the bag's own rule (UI-CONTRACT `bag-panel-width`), so the box never needs a UIScale |
| height | **110 px** | one name line, three short lines, and the close button's 26 px |
| close | the shared `CloseButton`, **100 x 26**, top right | UI-CONTRACT `close-rule`: no panel draws its own CLOSE |
| text | **BuilderSansBold, 16 px** | the card name size (`HudLayout.CARD_NAME`), the same text as a card name |
| lines | **at most 3**, each **at most 46 letters** | one press is one glance, never five pages of lore |
| the last press | the "…" button, and a second press on the same person within 12 s | the conversation ends with one press, not a menu |
| the walk | `WalkSpeed` **0** while the box is up, the old speed given back on close | talking is not walking |

## The four ways out (the same as the bag)

1. the CLOSE button (shared `CloseButton`),
2. a tap outside the box (a full-screen catcher **behind** the box, so the box is never under its own catcher),
3. the Escape key,
4. the bag key: the bag opens and the box gives way.

The box also closes itself after 20 s of no press.

## Measured in Play, pass 147 (BETA v396)

One press on the shopkeeper's own prompt, 4.00 studs away:

```
walk before 18, while talking 0 (box open true), after closing 18 (box open false)
box 340x110 at 1107,900 on 2554x1192; text Enum.Font.BuilderSansBold 16 px
close 100x26 at 1341,906 (box right edge 1447 minus 6 minus 100); More 44x26; catcher full screen
who='PERSON SHOPKEEPER'
text='Good ore buys good gear. | Bring me a core and we will talk.'  (2 lines)
after the second press: open=false, walkSpeed 18
```

The close button, the "…" button and the catcher are wired with `Activated` handlers; a GUI click cannot be
fired from a script in a live client, so those three are covered by `scripts/test/test_talk_box.py` and
`scripts/test/test_ui_contract.py` (`talk-close`, `talk-four-ways`) and by the numbers above (size, position,
ZIndex order), not by a simulated click.

Eleven people carry the prompt (`workspace.HG_TalkPrompts = 11`). No part is made, moved or deleted.

## Phone first, and where it sits

`HudLayout.talkBox` puts the box in a band centred 8 px above the bottom bar. If that band would sit on the
bag panel or the guide card, the box moves up above the guide card. On a 360 px tall screen nothing is free,
so there the box hides while a panel is open.

| screen | box | crossings with bar, top, banner, guide |
|---|---|---|
| 320 x 568 | 12, 402, 296 x 110 | 0 |
| 800 x 360 | 120, 104, 340 x 110 | 0 |
| 2554 x 1192 | 1107, 958, 340 x 110 | 0 |
