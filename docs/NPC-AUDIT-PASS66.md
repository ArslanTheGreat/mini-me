# NPC audit pass 66 - TEST ONLY

Base after fresh origin fetch before start: origin unchanged at `9632a7172`; fix/tests: `bc279ee0f`.
Fresh origin merges before push: `259470e5d` (pickaxe 112, map 68) merged in `d3eb74236`, then `448b3c380` (card 77) merged keeping both sides; final count mirror `11138`.
Mode: TEST ONLY, 0 Studio Play frames, no Studio writes, no save and no publish.

## Scope (four targets)

1. **Travel line rect counts only when really visible; talk box moves once without a jump.** `TalkBox.luau` keeps `liveTravelLine()` but now rejects an empty or whitespace-only TextLabel text, so a hidden, disabled or empty travel line returns nil and reserves no talk box space. `fitTalkBox` reads the live travel line and rejects candidates that cross it. `watch()` builds a blocker key from the live hint banner, live travel line and live DeepWell prompt rects, stores `lastBlockerKey`, and calls `place()` once only when the key changes while the box is visible. A hidden or empty line leaves the box in its base place; when the line appears the box moves once and stays there without a jump. Model checks cover hidden, empty and whitespace cases and single-placement key change.
2. **Four widgets clear at 320x568 and each returns to its own place when one closes.** `DeepWellClient.luau` adds a custom Deep Well prompt button (`HG_DeepWellPrompt` / `DeepWellPromptButton`) at y 110, 44 px high, width `min(340, max(160, w - 24))`, and sets the world `Summon` prompt with `ObjectText == "DEEP WELL"` to `Style = Custom`. `TalkBox.luau` adds `liveDeepWellPrompt()`, treats its live rect like a banner hit, adds clear bands above and below it, and rejects candidates that cross it. At 320x568 the hint banner, talk box, travel wait line and DeepWell prompt are pairwise clear; at 360x640 they are also clear. Because `watch()` includes the banner, travel line and DeepWell prompt in its blocker key, closing one re-places the talk box once back to its own place. Model checks cover both phone sizes, prompt close return and single placement.
3. **Long card page session with three hints blocked behind it.** Already correct after pass 65. Check run: `python3 -m unittest discover -s scripts/test -p 'test_npc_pass66_round1[34].py' -q` (2 tests OK, plus the pass 63/64/65 60 tests OK). `GuidanceHud.luau` read-only code is unchanged: `cardPageOpen()` blocks `showNextHint`, `hintsBlockedNow()` keeps `hintBusy` false and draws no banner under the page, and RenderStepped calls `showNextHint` after close. The model holds three hints for a long page session, then shows all three one at a time in order with no drop and no banner under the page. No HUD edit was needed.
4. **NPC away for 30 seconds: held prompt returns clean or expires clean.** `TalkBox.luau` adds `TALK_PROMPT_AWAY_SECONDS = 30`, `talkPromptAway` timestamps, `markPromptAway`, `clearPromptAway` and `expireAwayPrompts`. Out-of-range held prompts mark their away start; `expireAwayPrompts` runs at the start of `refreshTalkPrompts` (called every watch) and after 30 seconds clears both `heldForRelease` and `heldTalkPrompts` records and re-enables a live prompt. Reset clears the away table. If the NPC returns before 30 seconds the prompt re-enables clean and talks again; at 30 seconds or later the record expires clean with no ghost box and no stuck hold. Existing pass 65 restore pins stay intact.
- **Read-only files and guard:** `GuidanceHud.luau` at `ca1fdb4e...`, `HudLayout.luau` at `ffa0c3ee...` and the other 11 read-only names are untouched. `docs/HUD-READONLY-HASHES.json` still records 26 hashes for 13 read-only names and matches live. `TalkBox.luau` and `DeepWellClient.luau` BETA/map copies are byte-identical. Protected `Pickaxe.luau`, `Tools.luau` and `PickaxeJuice.luau` untouched; no movement or mine work.

## Rounds (20, fail-first)

| round | area | fix | proof |
| --- | --- | --- | --- |
| 01 | Travel line helper rejects empty text | Added empty/whitespace guard to `liveTravelLine`; model checks hidden, empty and whitespace return nil. | `captures/npc-audit-pass66/round-01/` TEST ONLY |
| 02 | Hidden or empty line reserves no space | Fit equals no-line fit when line is hidden or empty at 320x568. | `captures/npc-audit-pass66/round-02/` TEST ONLY |
| 03 | Travel line appears, box moves once | Watch blocker key and single placement model; source pins for key change and visible box. | `captures/npc-audit-pass66/round-03/` TEST ONLY |
| 04 | Fit rejects travel crossing; closed box no move | Fit keeps talk clear of travel line; watch closed makes no placement. | `captures/npc-audit-pass66/round-04/` TEST ONLY |
| 05 | DeepWell custom prompt button source | Prompt GUI, button name, y 110 and Custom style pins in both copies. | `captures/npc-audit-pass66/round-05/` TEST ONLY |
| 06 | Four widgets clear at 320x568 | Model proves banner, talk box, travel line, DeepWell prompt and guide clear and inside screen. | `captures/npc-audit-pass66/round-06/` TEST ONLY |
| 07 | Four widgets clear at 360x640 | Model proves clear at 360x640 and prompt sits between banner and guide. | `captures/npc-audit-pass66/round-07/` TEST ONLY |
| 08 | TalkBox reads live DeepWell prompt rect | Source pins for `liveDeepWellPrompt` and screen/button visibility guards. | `captures/npc-audit-pass66/round-08/` TEST ONLY |
| 09 | Fit includes DeepWell hit, bands and clear check | Source pins for `wellHit`, candidates and clear loop exclusion. | `captures/npc-audit-pass66/round-09/` TEST ONLY |
| 10 | Each widget returns to own place on close | Model shows talk returns to base when DeepWell prompt closes; hidden prompt returns nil. | `captures/npc-audit-pass66/round-10/` TEST ONLY |
| 11 | Watch key re-places once on prompt close | Blocker key model and source pins for `lastBlockerKey` single placement. | `captures/npc-audit-pass66/round-11/` TEST ONLY |
| 12 | DeepWell prompt handlers and layout source | Source pins for PromptShown/Hidden, guard, hold begin/end and viewport layout. | `captures/npc-audit-pass66/round-12/` TEST ONLY |
| 13 | Three hints behind long card page, one at a time | Already correct Target 3 check; model queues three hints, no banner under page, order preserved after close. | `captures/npc-audit-pass66/round-13/` TEST ONLY |
| 14 | Read-only hashes stay and no banner under page | 26-hash manifest matches live; GuidanceHud read-only; model shows all three hints in order. | `captures/npc-audit-pass66/round-14/` TEST ONLY |
| 15 | 30-second away timer and expire helper source | Source pins for `TALK_PROMPT_AWAY_SECONDS`, mark/clear/expire helpers and clear of held records. | `captures/npc-audit-pass66/round-15/` TEST ONLY |
| 16 | Away 29 seconds returns clean on return | Model returns talkable, opens again, held records cleared, no ghost or stuck hold. | `captures/npc-audit-pass66/round-16/` TEST ONLY |
| 17 | Away 30 seconds expires clean | Model expires, re-enables live prompt, clears held records, no ghost box or stuck hold. | `captures/npc-audit-pass66/round-17/` TEST ONLY |
| 18 | Expire called each watch and reset clears | Source pins for refresh expiry, away mark, reset clear and model checks. | `captures/npc-audit-pass66/round-18/` TEST ONLY |
| 19 | Pass 65 restore pins and away clock placement | Flat source pins keep pass 65 exact restore lines while away clock marks outside pcall. | `captures/npc-audit-pass66/round-19/` TEST ONLY |
| 20 | Full pass 66 contract and hash guard | 26 hashes match, BETA/map pairs identical, four-widget clear, Target 3 order, away return/expire clean. | `captures/npc-audit-pass66/round-20/` TEST ONLY |

## Checks

- Fail-first on clean pre-fix files at `9632a7172`: `Ran 20 tests FAILED (failures=20)`.
- Focused pass 66 after fix: `Ran 20 tests OK`.
- Pass 63/64/65: `Ran 60 tests OK` (pass 65 report had 140 including passes 61/62; no regression here).
- All NPC suite: `Ran 1327 tests OK (skipped=172)`.
- `proof_ledger.py --check`: clean, 20 `npc pass 66` TEST ONLY rows added.
- `queue_check.py`: `QUEUE OK`.
- `maintain.py`: final count mirror `11138` after clean origin merges `d3eb74236` and final `448b3c380`.
- 0 Studio Play frames, no Studio writes, no save and no publish.
- Owed on TahaLaptop Studio Play: check the four-widget 320x568 layout with hint banner, talk box, travel wait line and DeepWell prompt, travel line appearing/clearing, long card page three hints, and 30-second NPC absence return/expire.
