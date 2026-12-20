# NPC audit pass 67 - TEST ONLY

Base after fresh origin fetch before start: origin unchanged at `b0fddc0f7`; fix/tests: `71dfa6175`.
Fresh origin before close-out: `5ce298add` (pickaxe feel pass 113, map audit pass 69) merged in `59073a4ea` keeping both sides; fresh origin before push: `e8859a485` (card audit pass 78) merged keeping both sides in `d1daf61d3`; final count mirror `11218`.
Mode: TEST ONLY, 0 Studio Play frames, no Studio writes, no save and no publish.

## Scope (four targets)

1. **DeepWell prompt hidden while card page, shop or outfitters open; returns once after close only in range.** `DeepWellClient.luau` adds `pageOpenNow()` reading `EdgeMenu` (card page `CARDS`, shop/outfitters `Gear`/`Bag`), `HG_RevealCardOpen`, `FieldBag` ScreenGui enabled, `GirlCards` Collection page visible, and the DeepWell `screen`/`reveal` frames. `refreshWellPrompt()` hides the button and disables `HG_DeepWellPrompt` while a page is open and requires `wellPromptInRange(selectedWellPrompt)` through `promptDistance()` against the root part and `MaxActivationDistance`. `EdgeMenu` and `HG_RevealCardOpen` attribute changes plus Heartbeat refresh the state, so the button appears once after the page closes and only if still in range. Model checks prove close ordering for all three pages: hidden the whole time open, shown once on close, not shown if out of range at close.
2. **NPC prompt and DeepWell prompt together at 320x568: nearer one wins, other shows after walking away, no stack or loss.** `DeepWellClient.luau` tracks non-DeepWell shown prompts in `otherShownPrompts`; `nearestOtherPrompt()` compares live `promptDistance()` values inside each prompt's activation distance. If the NPC prompt is nearer, the DeepWell button stays hidden and the NPC prompt keeps its default style. If Deep Well is nearer, the DeepWell button shows and the other prompt gets `Style = Custom` with its original style saved in `suppressedOtherStyle`; walking away or PromptHidden restores the original style through `restoreOtherStyle` / `restoreAllOtherStyles`. Model checks prove exactly one prompt is visible in both nearer cases and the other appears with default style once the player walks away.
3. **Prompt button does not steal taps; touch size and phone place clear.** Checked at 320x568: the button is 296 x 44 px (minimum 44 px touch height), at x 12..308, y 110..154. It does not cross the walk stick `(6, 468, 44, 44)`, jump button `(270, 468, 44, 44)`, six bottom-bar buttons, or the right-edge party card slot `(208, 180, 96, 140)`. No play-view CARDS button remains in the bottom row (BAG, GEMS, PARTY, RIDE, SHOP, SET); the party card edge is clear. `promptGui.Enabled = true` only while the button is visible, `Enabled = false` and `Visible = false` otherwise, and `wellPromptButton.Active = true`; the hidden ScreenGui captures no tap and a tap on empty screen near the button still reaches the camera. Model checks cover taps inside the button, empty points right and below it, and the hidden state.
4. **Prompt during travel wait.** `DeepWellClient.luau` adds `travelWaitActive()` reading live `HG_TravelLine` ScreenGui/TextLabel with nonempty text starting `Wait `. `refreshWellPrompt()` holds the button hidden while the wait line is up and shows it once the line clears if still in range. `BETA_TravelNote` attribute changes and Heartbeat refresh the gate. If the player travels away mid-wait, `PromptHidden` and the ancestry/enabled guards clear `selectedWellPrompt`; clearing the wait line then leaves no ghost button. Model checks prove wait then show once, and travel away mid-wait with zero shows and no ghost.

## Rounds (20, fail-first)

| round | area | fix | proof |
| --- | --- | --- | --- |
| 01 | Target 1 page-open signals for card/shop/outfitters | `pageOpenNow` reads EdgeMenu, reveal flag, FieldBag, GirlCards Collection and DeepWell screen/reveal. | `captures/npc-audit-pass67/round-01/` TEST ONLY |
| 02 | Target 1 refresh gates on page and enabled GUI | Refresh hides/disables prompt while page open; EdgeMenu and reveal signals refresh. | `captures/npc-audit-pass67/round-02/` TEST ONLY |
| 03 | Target 1 card page close ordering | Model: hidden while open, shown once on close. | `captures/npc-audit-pass67/round-03/` TEST ONLY |
| 04 | Target 1 shop close ordering | Model: shop EdgeMenu/FieldBag hides, shown once on close. | `captures/npc-audit-pass67/round-04/` TEST ONLY |
| 05 | Target 1 outfitters close ordering and range at close | Model: outfitters hides, shown once in range, stays hidden out of range. | `captures/npc-audit-pass67/round-05/` TEST ONLY |
| 06 | Target 1 close order hook paths | Source pins for refresh, signals, Heartbeat and PromptHidden cleanup. | `captures/npc-audit-pass67/round-06/` TEST ONLY |
| 07 | Target 2 track other shown prompts | Separate PromptShown handler records non-DeepWell prompts; PromptHidden clears them. | `captures/npc-audit-pass67/round-07/` TEST ONLY |
| 08 | Target 2 distance and range helpers | Source pins for `promptDistance`, `wellPromptInRange` and nearest comparison. | `captures/npc-audit-pass67/round-08/` TEST ONLY |
| 09 | Target 2 NPC nearer wins | Model: one prompt shown, NPC default style, DeepWell hidden. | `captures/npc-audit-pass67/round-09/` TEST ONLY |
| 10 | Target 2 DeepWell nearer wins | Model: DeepWell shown, NPC suppressed to Custom style with restore source pins. | `captures/npc-audit-pass67/round-10/` TEST ONLY |
| 11 | Target 2 walk away shows the other | Model: both directions keep one prompt shown, other returns with default style. | `captures/npc-audit-pass67/round-11/` TEST ONLY |
| 12 | Target 2 hidden clears other and restores style | Source pins for PromptHidden cleanup and restoreAllOtherStyles. | `captures/npc-audit-pass67/round-12/` TEST ONLY |
| 13 | Target 3 touch size and place | 296x44 button clear of stick, jump, bottom row and party card slot. | `captures/npc-audit-pass67/round-13/` TEST ONLY |
| 14 | Target 3 hidden state and near taps reach camera | Model: tap inside button consumed; taps right/below reach camera; hidden GUI captures nothing. | `captures/npc-audit-pass67/round-14/` TEST ONLY |
| 15 | Target 3 cards button and full-screen catcher | No play-view CARDS button; party edge clear; no full-screen button catcher; near taps reach camera. | `captures/npc-audit-pass67/round-15/` TEST ONLY |
| 16 | Target 4 travel wait gate source | Source pins for `travelWaitActive`, HG_TravelLine TextLabel and `Wait ` text match. | `captures/npc-audit-pass67/round-16/` TEST ONLY |
| 17 | Target 4 walk in during wait, show after line | Model: hidden during wait, shown once after line clears. | `captures/npc-audit-pass67/round-17/` TEST ONLY |
| 18 | Target 4 travel away mid-wait stops clean | Model: zero shows and no ghost after line clears; source pins clear selected prompt. | `captures/npc-audit-pass67/round-18/` TEST ONLY |
| 19 | Target 4 refresh signals and prompt guards | Source pins for BETA_TravelNote, Heartbeat, safe refresh and prompt type guard. | `captures/npc-audit-pass67/round-19/` TEST ONLY |
| 20 | Full pass 67 contract and hash guard | 26 hashes for 13 read-only names match, BETA/map pairs identical, all four target models and markers. | `captures/npc-audit-pass67/round-20/` TEST ONLY |

## Checks

- Fail-first on clean pre-fix files at `b0fddc0f7`: `Ran 20 tests FAILED (failures=20)`.
- Focused pass 67 after fix: `Ran 20 tests OK`.
- Pass 66 pins after fix: `Ran 20 tests OK`.
- All NPC suite: `Ran 1347 tests OK (skipped=172)`.
- Full suite after fresh origin merge: ``Ran 11198 tests FAILED (failures=491, errors=68, skipped=1884)` with baseline failures/errors outside the NPC lane`.
- `proof_ledger.py --check`: clean, 20 `npc pass 67` TEST ONLY rows added.
- `queue_check.py`: `QUEUE OK`.
- Read-only guard: `docs/HUD-READONLY-HASHES.json` still 26 hashes for 13 names and matches live; `GuidanceHud.luau` at `ca1f...`, `HudLayout.luau` at `ffa0...` untouched. `DeepWellClient.luau` BETA and map copies byte-identical. Protected `Pickaxe.luau`, `Tools.luau`, `PickaxeJuice.luau` untouched; no movement or mine work.
- Fresh origin merge: `5ce298add` (pickaxe feel pass 113, map audit pass 69) merged in `59073a4ea` keeping both sides; final fresh origin `e8859a485` (card audit pass 78) merged keeping both sides in `d1daf61d3`; final count mirror `11218` (origin 11198 + 20 pass 67 tests).
- 0 Studio Play frames, no Studio writes, no save and no publish.
- Owed on TahaLaptop Studio Play: check the DeepWell prompt hidden under card/shop/outfitters page and returning once after close, two-prompt nearer-wins at 320x568, phone touch clearance near prompt, and prompt during travel wait.
