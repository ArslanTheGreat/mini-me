# NPC audit pass 65 - TEST ONLY

Base after fresh origin fetch before start: origin unchanged at `dc9a9d3d7`; fix/tests: `502443bec`.
Mode: TEST ONLY, 0 Studio Play frames, no Studio writes, no save and no publish.

## Scope (four targets)

1. **Hint banner, talk box and travel wait line on a small phone.** `TalkBox.luau` adds `liveTravelLine()`. It reads the live `HG_TravelLine` ScreenGui from `PlayerGui`, requires the GUI enabled and its TextLabel visible, and takes `AbsolutePosition` and `AbsoluteSize` with finite positive number guards. `fitTalkBox` reads the live published banner rect through `publishedHintBanner()` and `liveTravelLine()`, treats a travel line hit like a banner hit before the early return, tries clear bands above and below the travel line, and rejects any candidate that crosses the live travel line. Geometry model checks 320x568 and 360x640: the active live hint banner, talk box and travel wait line are pairwise clear. The banner rect is read live with `HintBannerActive == true` and positive numbers, and nothing overlaps.
2. **NPC talk opened while the travel wait line counts down.** Already correct. The check runs the model at 320x568 and 360x640: the talk box opens clear of the live travel wait line, both rects stay inside the screen, the countdown text changes and end do not call `TalkBox.place()`, and the talk rect is identical during the wait line and after the countdown ends with no clip. `TalkBox` has no `BETA_TravelNote` listener or travel signal hook. No extra change was needed for this target beyond the live travel line fit in target 1.
3. **Guidance hints while the card page is open.** `GuidanceHud.luau` adds `cardPageOpen()`, which is true when `EdgeMenu` is a non-empty string or `HG_RevealCardOpen == true`, and `hintsBlockedNow()`, which also checks `gui.Enabled` and `guideHidden`. `showNextHint` returns before `hintBusy`, `Visible`, text or the timer when hints are blocked, so hints queue and no banner is drawn under the page. The RenderStepped `hideGuide` path includes `cardPageOpen()` and hides and clears the banner rect; when the page closes and `hideGuide` is false, RenderStepped calls `showNextHint`. Queued hints then show one at a time through `HINT_SHOW_SECONDS`, with the live rect published only for the shown hint.
4. **NPC teleported away by the server mid prompt.** `TalkBox.luau` fixes the held prompt recovery. `restoreHeldForRelease` keeps out-of-range held entries recorded while the NPC is away instead of dropping them; it removes an entry only when the prompt is gone or already enabled, or after it re-enables a prompt in range with gates clear. `refreshTalkPrompts` keeps an alive out-of-range entry in `heldTalkPrompts` instead of dropping it, so the prompt is re-enabled when the NPC returns. Existing `NpcTalk.luau` `refreshTalkRanges` and `closeRangeTalk` release the hold, clear the last line and last state, finish guidance, fire the empty client close and count `HG_TalkRangeClosed`. The model proves the talk closes with no ghost box, the hold is released, and the same NPC prompt is talkable again on return.
- **Read-only files and guard:** `HudLayout.luau` is untouched at pass 63 hash `ffa0c3ee...`; the other 11 read-only names are untouched. Only the recorded `GuidanceHud.luau` hash is updated for the target 3 HUD queue change, as pass 64 did for its HUD attribute change. `docs/HUD-READONLY-HASHES.json` still records 26 hashes for 13 read-only names and matches live.

## Rounds (20, fail-first)

| round | area | fix | proof |
| --- | --- | --- | --- |
| 01 | Live travel line helper | Added liveTravelLine reading HG_TravelLine TextLabel AbsolutePosition and AbsoluteSize with gone/empty guards. | `captures/npc-audit-pass65/round-01/` TEST ONLY |
| 02 | Fit reads travel line before early return | fitTalkBox reads liveTravelLine and treats a travel hit like a banner hit before the early return. | `captures/npc-audit-pass65/round-02/` TEST ONLY |
| 03 | Travel candidates and 320 clear | Added above/below travel line candidates; model proves banner, talk box and travel line clear at 320x568. | `captures/npc-audit-pass65/round-03/` TEST ONLY |
| 04 | Clear loop excludes travel line and 360 clear | Candidate clear check rejects travelLine crossing; model proves three items clear at 360x640. | `captures/npc-audit-pass65/round-04/` TEST ONLY |
| 05 | Three items clear at 320 with live banner | Model proves active live banner, talk box and travel line pairwise clear at 320x568. | `captures/npc-audit-pass65/round-05/` TEST ONLY |
| 06 | Three items clear at 360 and banner live | Model proves pairwise clear at 360x640 and inactive banner attrs ignored; source reads HintBannerActive. | `captures/npc-audit-pass65/round-06/` TEST ONLY |
| 07 | Live rects only, no HUD geometry fallback | TalkBox uses live banner attrs and live travel label rect only; no HudLayout.hintBanner or geometry fallback. | `captures/npc-audit-pass65/round-07/` TEST ONLY |
| 08 | Target 1 pair identical and marked | Both TalkBox copies match with Pass 65 target 1 markers and pass 63/64 pins kept. | `captures/npc-audit-pass65/round-08/` TEST ONLY |
| 09 | Talk open during wait line stays put | Model fits same talk rect during wait line and after countdown removed at 320 and 360; no BETA_TravelNote listener. | `captures/npc-audit-pass65/round-09/` TEST ONLY |
| 10 | Target 2 both readable and no clip | Model proves both inside viewport and pairwise clear during countdown and unchanged after end; no travel-triggered place. | `captures/npc-audit-pass65/round-10/` TEST ONLY |
| 11 | Card page open checks both signals | cardPageOpen checks EdgeMenu and HG_RevealCardOpen; hintsBlockedNow guards GUI and hidden guide. | `captures/npc-audit-pass65/round-11/` TEST ONLY |
| 12 | showNextHint waits under card page | showNextHint returns before Visible or timer when hintsBlockedNow is true. | `captures/npc-audit-pass65/round-12/` TEST ONLY |
| 13 | Hints queue under page then show first | Model keeps hints queued with no active banner under page; first shows after close. | `captures/npc-audit-pass65/round-13/` TEST ONLY |
| 14 | RenderStepped shows queued hint on close | RenderStepped calls showNextHint when hideGuide is false; model shows the queued hint after close. | `captures/npc-audit-pass65/round-14/` TEST ONLY |
| 15 | Queued hints show one at a time | Model drains queued hints one per timer; timer hides, clears rect and calls showNextHint. | `captures/npc-audit-pass65/round-15/` TEST ONLY |
| 16 | Card page hides guide and clears active | hideGuide includes cardPageOpen; bannerVisible false; published attrs inactive when guide hidden. | `captures/npc-audit-pass65/round-16/` TEST ONLY |
| 17 | Pass 64 contract and GuidanceHud pair | GuidanceHud BETA/map identical with pass 64 active/clear, live publish and Pass 65 card queue pins. | `captures/npc-audit-pass65/round-17/` TEST ONLY |
| 18 | Released prompt stays recorded while away | restoreHeldForRelease keeps out-of-range entry until NPC returns in range; model gives talkable on return and no ghost. | `captures/npc-audit-pass65/round-18/` TEST ONLY |
| 19 | Gate-held prompt waits and server closes clean | refreshTalkPrompts keeps heldTalkPrompts entry while out of range; existing server closeRangeTalk releases hold, clears last and fires empty close. | `captures/npc-audit-pass65/round-19/` TEST ONLY |
| 20 | Pass 65 full contract and hash guard | All target markers and pairs checked; 26 hashes match live; HudLayout at ffa0 untouched; models pass. | `captures/npc-audit-pass65/round-20/` TEST ONLY |

## Checks

- Fresh origin fetch before start: origin unchanged at `dc9a9d3d7`.
- Fail-first against clean pre-fix worktree at `dc9a9d3d7`: all 20 rounds failed first (`FAIL_FIRST_FAILURES=20`).
- Focused pass 65 on edited tree: `Ran 20 tests OK`.
- Pass 63/64/65 suites: `Ran 140 tests OK (skipped=16)`.
- All NPC suite: `Ran 1312 tests OK (skipped=172)`.
- BETA/map byte-identical: `GuidanceHud.luau`, `TalkBox.luau`; `HudLayout.luau` untouched at ffa0 and identical.
- Hash guard manifest: 26 recorded sha256 hashes for 13 read-only names match live; only the `GuidanceHud.luau` pair hash updated for the target 3 HUD queue; other 11 read-only names untouched.
- 20 `npc pass 65` TEST ONLY rows in `docs/PROOF-LEDGER.md`; `proof_ledger.py --check` clean; `queue_check.py` -> `QUEUE OK`.
- Count mirror synced to 10958 tests. No Luau binary on this VM, so runtime Luau pins skip. TEST ONLY, 0 Studio Play frames, no Studio writes, no save and no publish.

## Owed on TahaLaptop Studio Play

1. On a 320x568 and 360x640 phone, show the hint banner, an NPC talk box and the travel wait line at the same time: all three are clear of each other with no clipping or overlap.
2. Open an NPC talk while the travel wait line counts down: both stay readable, and when the countdown ends nothing moves or clips.
3. Open the card page or card reveal overlay, fire Guidance hints: none draws banner under the page; close the page and the queued hints show one at a time with the rect matching the shown banner.
4. Start a talk from an NPC prompt (also try with E or touch held and with the prompt held behind a panel), then have the server teleport that NPC far away: the prompt closes clean, the hold releases, no ghost box stays; when the same NPC returns it is talkable again.
5. Confirm no red Output from GuidanceHud or TalkBox. Earlier pass checklists remain owed.
