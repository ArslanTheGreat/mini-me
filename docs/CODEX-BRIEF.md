# CODEX-BRIEF - the two jobs waiting on BETA's phone HUD and ore break

Written by Boofy (Buffy) on 2026-12-13 15:48 local, for Codex to pick up.
The game is **Hidden Gems**, Roblox. The place is **BETA**, place id `102583151469622`, universe `10783977372`.
Nothing is published and nothing may be published. The single `save_place` from our side keeps aborting, so the owner (Pyro 71) presses Ctrl+S by hand; the version that Roblox holds is **457**.

## Rules that must not change, in either job

- Phone first. No real-time combat. No voxel mining. The town is safe.
- The server owns rewards and saves. Every tunable number lives in `ReplicatedStorage.Shared.Config`.
- HUD layout numbers live in `ReplicatedStorage.Shared.HudLayout`.
- Do not touch Roblox's own jump button or thumbstick. An earlier pass put a `JUMP` label on it and moved it; that was removed by hand and must not come back.
- Do not change: ore payouts, the node contract, hits per grade, respawn timers, shop items and prices, the ride code, the save format, travel doors, the mine entrance, or the bag and gems panels.
- **Only one chat may use Studio Play mode on a place at a time.** A second chat keeps finding Studio back in Play and cannot edit scripts. If Play is not yours, wait; do not stop another pass.

## Job 1 - phone HUD placement

The owner's screenshot with red circles and arrows is the source of truth. In words:

1. The three resource chips (shards, fragments, and the small pills with `0`) go to the **top left**, as a currency strip.
2. `FINAL 0%`, the round `PICK 1 / PARTY` button, the green Lumen chip and the small heart go to the **top right** corner, as one small quiet group.
3. `NEXT: ...` is the **top centre** item, one line, and must not sit under Roblox's buttons.

What popular Roblox games do, from Roblox's own UI guidance: top left currency, level and XP; top centre objective or timer; top right settings and menu; left edge shop and inventory launchers; bottom centre health and hotbar; bottom right action buttons near the jump button. Roblox also says to keep `ScreenGui.ScreenInsets` at `CoreUISafeInsets` so our UI never slides under its top bar or a notch, and to pin corner elements with `AnchorPoint`.

Exact numbers:

| element | place | size |
|---|---|---|
| currency group | top left, 12 px from left, 8 px below the Roblox inset | chips 24 px tall, 11 px text, max 96 px wide, 4 px apart |
| objective strip | top centre | one 28 px line, at most 55% of the screen width, cuts its own text with `...` |
| `FINAL` and `PICK 1 / PARTY` | top right, 12 px from the edge, 6 px apart, one row | 44 px each |
| bottom action row | unchanged | buttons 44 to 56 px |
| quest card | bottom left, unchanged | 54 px tall, `FIELD GUIDE` 44 px |
| notices | unchanged | 24 px, one at a time, big for 0.8 s then shrinking into the card in 0.3 s |
| mine prompt | above the action row, unchanged | 54 x 44 px |

Keep the whole interface under **25%** of a 320x570 screen, the middle of the screen clear, every tap target at least **44 x 44 px** with **6 px** clear.

Proof: extend the geometry test so it fails on an overlap at 320, 375, 390 and 430 px wide and at 390x844, on a target under 44 px, on a label wider than its button, on coverage over 25%, and on any element sitting under the Roblox top-left buttons. Then a phone-emulator screenshot at 390x844 with the shop closed and one with an ore prompt showing.

## Job 2 - how an ore break looks

The owner's reference is `hidden gems planning/reference/RDT_20261212_032033.mp4` on his desktop, with 8 still frames in `reference/OreReferenceFrames/`. The block in the clip is a cherry tree, but the hit-wear-break shape is the read he wants:

- The block is not smashed to nothing. It wears in stages; the cut gets wider and deeper each hit.
- Each hit: a soft cream dust puff at the contact point plus a brief bright halo. No big chips fly on a normal hit.
- Last hit: the upper body gives way, then **3 large box-shaped slabs** tumble and spin for about 1 s and come to rest on the ground.
- A stump stays at the base, about waist height, splintered lighter top, darker sides.
- The pieces are much lighter than the body, so they read against rock and ground.
- The quiet ends when the slabs land: that is the loudest moment.

Build it as: keep the wear stages and the hit dots; on the final stage keep a stump about 30% of the original height, break 3 or 4 pieces of about a third each off the top, tumble them about 1 s, let them rest 3 s, then fade; keep the stump 2 s, then the node respawns on its existing timer. Soft knock per hit, one heavier low thud when the slabs land. The pieces are not collectable and do not block movement. If they cost too much on a phone, use fewer and say so.

## Where the code lives in BETA

- `ReplicatedStorage.Shared.HudLayout` - the layout numbers.
- `StarterPlayer.StarterPlayerScripts.BetaClient.VillageSnipeHud` - the bottom row, the top strip, the quest card and the touch layout (563 lines after the jump fix).
- `BetaClient.HudNotices` - the notice lane and the shrink into the quest card.
- `BetaClient.FieldBag`, `BetaClient.BagClient`, `BetaClient.HudButtons` - the bag and gems panels.
- `ServerScriptService.BetaServer.OreRevamp` - the wear stages, the hit dots and the break.
- `BetaServer.PhysicalMining` - the swing, the spark, the knock, the refusal text.
- `BetaServer.Ride` - the ride items.

## What to send back

End with: where each HUD group sits in pixels from its corner, the test result, the screenshot paths, the ore numbers (pieces, tumble time, fade, respawn), and what the owner should check on his phone.
