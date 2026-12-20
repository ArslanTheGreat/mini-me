# NPC audit pass 64 - TEST ONLY

Base after fresh origin fetch before start: origin unchanged at `647cd1e69`; fix/tests: `8deda5ed2`.
Mode: TEST ONLY, 0 Studio Play frames, no Studio writes, no save and no publish.

## Scope (four targets)

1. **Banner attributes when no banner is on screen.** `GuidanceHud.luau` adds `HintBannerActive` and `clearHintBanner()`. `clearHintBanner` sets `HintBannerActive` false and `HintBannerX/Y/W/H` to `0`. `publishHintBanner(hb)` publishes the live rect only when the banner is built, `hintBanner.Visible` is true, `gui.Enabled` is true and the guide is not hidden; otherwise it clears the rect. `clearHints`, the hint timer and the hidden-guide path all clear the attributes. `TalkBox.luau` `publishedHintBanner()` requires `HintBannerActive == true` and positive live rect numbers, so TalkBox never avoids an old rect that is not on screen.
2. **Two hints on the same frame.** `showNextHint` sets `hintBanner.Text` and `Visible` true, then publishes `hintBannerRect` (or `bannerRectNow()` before layout). A second hint in the same frame only queues because `hintBusy` is true, so it cannot overwrite the shown banner's rect. On timer hide, `clearHintBanner()` runs before the next hint shows and publishes its live rect. `bannerRectNow()` uses the same viewport and guide panel width as layout, so the attribute rect matches the drawn banner.
3. **Talk box and banner at different sizes, including two-row phone bar.** TalkBox reads the live published rect only through `publishedHintBanner()`; it has no old geometry fallback and no `HudLayout.hintBanner`. Geometry model checks 320x568, 360x640, 390x844 and 1280x720; 320 and 360 use the two-row bottom bar and the talk box stays clear of the live banner, guide panel and bar. At 320x568 the inactive old rect is ignored and the active live rect is avoided.
4. **Hash guard scratch proof.** On temporary copies only: a copy of `HudLayout.luau` passes the guard, one flipped byte makes the guard fail for that path, restore makes it pass; the real file sha256 is unchanged. The same proof runs on a temporary `Shop.luau` copy. The real read-only files are never changed. `docs/HUD-READONLY-HASHES.json` records 26 hashes for 13 read-only names; pass 64 updates the `GuidanceHud.luau` hash for the explicit banner attribute change and keeps `HudLayout.luau` at its pass 63 hash `ffa0c3ee...` with no pass 64 edit.

## Rounds (20, fail-first)

| round | area | fix | proof |
| --- | --- | --- | --- |
| 01 | Clear hint banner attributes | Added clearHintBanner setting HintBannerActive false and X/Y/W/H to 0; called at init, clear, timer hide and hidden states. | `captures/npc-audit-pass64/round-01/` TEST ONLY |
| 02 | Publish only a drawn banner | publishHintBanner now requires hintBannerRef.Visible, gui.Enabled and guide not hidden; otherwise it clears the rect. | `captures/npc-audit-pass64/round-02/` TEST ONLY |
| 03 | Hidden guide hides banner and clears rect | RenderStepped tracks guideHidden and banner visibility, hiding the banner and clearing or republishing the live rect. | `captures/npc-audit-pass64/round-03/` TEST ONLY |
| 04 | clearHints clears published rect | clearHints hides the banner and calls clearHintBanner so TalkBox sees no banner. | `captures/npc-audit-pass64/round-04/` TEST ONLY |
| 05 | Timer hide clears then next hint publishes | Timer hides, clears attributes, then showNextHint publishes the live rect after setting text and Visible. | `captures/npc-audit-pass64/round-05/` TEST ONLY |
| 06 | TalkBox ignores inactive or zero rect | publishedHintBanner requires HintBannerActive true, live numeric rect and positive width and height. | `captures/npc-audit-pass64/round-06/` TEST ONLY |
| 07 | Two hints same frame publish shown one | Queue shows the first hint and publishes its rect; the second only queues and cannot overwrite the live rect. | `captures/npc-audit-pass64/round-07/` TEST ONLY |
| 08 | Next queued hint republishes matching rect | Timer clear then showNextHint publishes the live rect for the next shown hint. | `captures/npc-audit-pass64/round-08/` TEST ONLY |
| 09 | bannerRectNow matches live layout | bannerRectNow uses the live viewport and guide panel width; layout stores hintBannerRect and publishes the same rect. | `captures/npc-audit-pass64/round-09/` TEST ONLY |
| 10 | Guide hidden then restored republishes | RenderStepped republishes on hidden to visible transition and clears on visible to hidden. | `captures/npc-audit-pass64/round-10/` TEST ONLY |
| 11 | Disabled GuideHud clears and reenable republishes | bannerVisible requires gui.Enabled; publish also clears when disabled. | `captures/npc-audit-pass64/round-11/` TEST ONLY |
| 12 | Talk box clear at phone and desktop sizes | Model fits 320x568, 360x640, 390x844 and 1280x720 clear of live banner and guide panel; 320 and 360 bars are two-row. | `captures/npc-audit-pass64/round-12/` TEST ONLY |
| 13 | Narrow two-row phone stays clear | Model confirms two-row bar, live rect and fit clear of banner, guide panel and bar. | `captures/npc-audit-pass64/round-13/` TEST ONLY |
| 14 | Inactive old rect is not avoided | Model shows inactive old rect ignored and active live rect avoided. | `captures/npc-audit-pass64/round-14/` TEST ONLY |
| 15 | TalkBox reads live rect only | Source reads HintBannerActive and the four live attributes only; no HudLayout.hintBanner and no geometry fallback. | `captures/npc-audit-pass64/round-15/` TEST ONLY |
| 16 | Scratch HudLayout one byte fails then restores | Temp copy of HudLayout passes, one flipped byte fails the guard for that path, restore passes; real sha256 unchanged. | `captures/npc-audit-pass64/round-16/` TEST ONLY |
| 17 | Scratch Shop one byte fails then restores | Temp copy of Shop passes, one flipped byte fails, restore passes; real sha256 unchanged. | `captures/npc-audit-pass64/round-17/` TEST ONLY |
| 18 | Guard stays and HudLayout stays read-only | Manifest has 26 hashes matching live; HudLayout beta and map both keep pass 63 hash ffa0 and no pass 64 edit. | `captures/npc-audit-pass64/round-18/` TEST ONLY |
| 19 | HUD pairs identical and pass 63 contract kept | GuidanceHud, TalkBox and HudLayout pairs match; active attributes and pass 63 publication remain. | `captures/npc-audit-pass64/round-19/` TEST ONLY |
| 20 | Pass 64 end-to-end static contract | All target markers present, inactive attrs null, scratch guard model passes, narrow live fit clear. | `captures/npc-audit-pass64/round-20/` TEST ONLY |

## Checks

- Fresh origin fetch before start: origin unchanged at `647cd1e69`.
- Fail-first against clean pre-fix worktree at `647cd1e69`: all 20 rounds failed first (`FAIL_FIRST_FAILURES=20`, `FAIL_FIRST_ERRORS=0`).
- Focused pass 64 on edited tree: `Ran 20 tests OK`.
- Pass 62/63/64 suites: `Ran 60 tests OK`.
- All NPC suite: `Ran 1292 tests OK (skipped=172)`.
- Earlier pass 5x suite: 220 tests OK (skipped=17); pass 60/61 focused: 40 tests OK.
- BETA/map byte-identical: `GuidanceHud.luau`, `TalkBox.luau`; `HudLayout.luau` untouched and identical.
- Hash guard manifest: 26 recorded sha256 hashes for 13 read-only names match live; scratch one-byte proof fails then restores.
- 20 `npc pass 64` TEST ONLY rows in `docs/PROOF-LEDGER.md`; `proof_ledger.py --check` clean; `queue_check.py` -> `QUEUE OK`.
- Count mirror synced to 10875 tests. No Luau binary on this VM, so runtime Luau pins skip. TEST ONLY, 0 Studio Play frames, no Studio writes, no save and no publish.

## Owed on TahaLaptop Studio Play

1. Let a Guidance hint finish or clear, then open a talk box: TalkBox does not dodge the old banner rect; the box sits clear only while the banner is actually visible.
2. Trigger two hints on the same frame from two sources: one banner shows, the next queues, and the published rect matches the visible banner with no jump or mismatch.
3. On a narrow phone with the two-row bottom bar, show a hint and a talk together: the talk box stays clear of the live banner, guide panel and bar.
4. Hide the guide with the edge menu or disable GuideHud while a hint is up: the banner goes off and no old rect is avoided; restoring republishes the live rect.
5. Confirm no red Output from GuidanceHud or TalkBox. Earlier pass checklists remain owed.
