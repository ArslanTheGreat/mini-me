# MAP-AUDIT-20 round 1 inputs from the repo desk

Built 2026-12-15 23:05 UTC from static repo reading only. No Studio or Play read, no live part dump,
and no game code changed. Scope: our scripts under `projects/hidden-gems-beta/src`, excluding
Boofy's 13 read-only files (`HudLayout`, `HudButtons`, `HudClient`, `VillageSnipeHud`, `Shop`,
`Outfitters`, `FieldBag`, `HudNotices`, `BagClient`, `Config`, `GuidanceHud`, `WalletHud`, `Boot`).
The build chat owns the round 1 heading and fixes; its round 1 heading was posted at 22:58 UTC in
`c5469fa`. Every finding below gives file and line, why it is unacceptable in a live game, and a
concrete fix.

## Status after rounds 2 to 20 and final QC (2026-12-15 23:18 to 2026-12-16 01:24 UTC)

Checked statically from the repo at 2026-12-16 01:30 UTC. No Studio or Play proof exists here.
Rounds 12 to 20 closed the residual motion ownership and the remaining client loops; the final
assessment is `6dc44bf3`.

- **A1 fixed (round 2, `18fbc0e`):** GearPanel moved from G to K, G belongs to QualityClient only,
  and both handlers ignore a focused text box. `test_round2_audit` guards all of it.
- **A2 fixed (rounds 2-3, `18fbc0e`, `4c82fa3`):** ToolInput no longer binds Q; round 3 moved party
  rotation from Q to R with a focused-textbox guard, so Q belongs to the loose-core TakePrompt
  only. `test_round3_audit` guards key ownership.
- **A3 fixed (round 2, `18fbc0e`):** QualityClient saves and restores exact `CastShadow` and light
  `Enabled` state, tracks parts and lights added while LOW, removes the 4,000-part cutoff, and
  restores on HIGH and player removal. `test_round2_audit` guards it; round 3 clamps the settings
  panel to the screen.
- **A4 fixed (round 2, `18fbc0e`):** VillageReveal uses `toastToken` and a tokenized `hide(token)`
  with `cancelFades`, so an old delayed hide cannot close a newer toast. `test_round2_audit`
  guards the code; no engine timing test exists yet; round 3 clamps the toast to the screen.
- **A5 fixed (round 4, `04885bb`):** `skipConn` sits beside `cinemaConn`, is disconnected and
  cleared in `endReveal` and before a new reveal, and skip input ignores a focused text box.
  `test_round4_audit` guards it.
- **B1 fixed (round 7, `040d13a`):** one cached `RaycastParams` per character, vault probed only on
  jump intent while grounded and moving forward, climb probe at most 10 Hz keyed by facing
  direction. `test_round7_audit` guards it.
- **B2 fixed (round 5, `e4d83b9`):** ToolInput is event driven with no Heartbeat, hooks added tools,
  restores spyglass FOV and writes shield colour only on change. `test_round5_audit` guards it.
- **B6 fixed (round 6, `db6a057`):** RushHud uses attribute-driven `refresh()` with cached change
  checks and a bounded 0.25 s tick only while open. `test_round6_audit` guards it.
- **C1 fixed (round 3, `4c82fa3`):** the six panels clamp or reflow to the screen at 320 px with
  44 px tap targets; `test_round3_audit` guards the clamps.
- **C2 fixed (round 2, `18fbc0e`):** no U+00C2 or U+FFFD remains in
  `projects/hidden-gems-beta/src/**/*.luau`; the six files use ASCII dashes. `test_round2_audit`
  guards the whole source tree.
- **C3 fixed (round 4, `04885bb`):** `SprintBar.luau:34` is 14 px with a 44 x 18 label, and the UI
  contract font check now includes SprintBar. `test_round4_audit` guards both; the read-only
  `HudButtons` 11 px row is still the only UI contract red.
- **B3 fixed (round 10, `495e803`):** `HGFootIK` connects its loop only while `HG_RigIK` or
  `HG_FootIK` is true, watches those BoolValues and reads them once per active tick; `FootIK`
  stays an unwired pure library per `docs/FOOT-IK.md` with start/stop cleanup verified.
  `test_round10_audit` guards both.
- **B4 fixed (rounds 11-12, `a7c1c1b`, `e0d5b84`, `5425b92`):** `WorldMotion` ticks about 8 Hz and
  no longer rescans on movement; `WorldMotionClient` merges creature discovery into one startup
  scan, adds streamed parts through `DescendantAdded` and skips `WorldFX`, plant wind parts and
  creature `Head` parts; `CreatureIdle` collects once at startup and recounts on an added wanted
  creature. `test_round11_audit` and `test_round12_audit` guard it.
- **B5 fixed (round 8, `920ef36`):** `PickaxeJuiceClient` pools two Sounds on the character root
  with no per-hit allocation, gates impact prints behind `DEBUG = false`, and reads
  CollectionService-tagged GemCores through a short table; `PhysicalMining` tags spawned cores.
  `test_round8_audit` guards it.
- **B7 fixed (round 9, `d3d04e2`):** `GirlCompanions` reuses cards by party key, draws art only on a
  signature change, keys `smoothed` by slot and clears it on rebuild, returns early from
  RenderStepped when cards are off and guards B while text is focused. `test_round9_audit` guards
  it.

## A. Input, controls and state faults

### A1. The G key does two actions at once

- **Files and lines:** `client/QualityClient.luau:51-58` and `client/GearPanel.luau:300-310`.
- **Why unacceptable:** both client scripts connect `UserInputService.InputBegan` and both fire on
  `Enum.KeyCode.G` with no shared owner. One press switches LOW/HIGH quality and opens or closes the
  girl gear panel together. Two unrelated systems fighting over one key looks broken immediately.
- **Fix:** give each action its own key. Keep G for quality and move GearPanel to a free key (for
  example K, not bound anywhere in `src`), or drop the global quality key and use only the QUALITY
  button that already exists in the settings panel (`QualityClient.luau:116-137`). Add an explicit
  `UserInputService:GetFocusedTextBox() ~= nil` guard to both handlers as well.

### A2. The Q key does three things at once

- **Files and lines:** `client/GirlCardsClient.luau:535-548` rotates the party on Q;
  `client/ToolInput.luau:107-108` binds `HG_Use` to right click, Q and ButtonY;
  `server/PhysicalMining.luau:580-588` sets the loose-core `TakePrompt` key to Q.
- **Why unacceptable:** one Q press can rotate the party, fire the tool-use remote and activate the
  loose-core prompt at the same time. It is worst near a dropped core with a non-pickaxe tool in
  hand; even with the pickaxe equipped, party rotation and Take both fire.
- **Fix:** leave Q to the world `TakePrompt`. Move party rotation to an unbound key or a button in
  the cards panel, and remove Q from the desktop `HG_Use` binding (right click already exists; keep
  ButtonY for gamepad). Then grep all `Enum.KeyCode` bindings in `src` and add a test that fails on
  any key owned by two live actions.

### A3. LOW quality never restores part shadows or original lights, and misses later parts

- **File and lines:** `client/QualityClient.luau:26-49` (lights at 30-33, shadows at 34-46).
- **Why unacceptable:** switching to LOW sets `CastShadow = false` on the first 4,000 parts found
  by walking `workspace:GetDescendants()`, then stops. Switching back to HIGH only re-enables
  lights; it never restores `CastShadow` on those 4,000 parts, so shadows stay off for the rest of
  the session. HIGH also sets every light to `Enabled = true`, losing lights that were originally
  disabled, and on LOW the alternating pattern is by array index, not by scene relevance. Parts
  that arrive later (respawn, effects, replicated props) are never given the LOW state at all.
- **Fix:** keep saved tables (`savedShadows[part]`, `savedLights[light]`) when changing state; on
  LOW save each original value once and apply the culling, on HIGH restore the exact saved values
  and clear the tables. Remove the arbitrary 4,000-part cutoff or make the selection deliberate
  (distance/tag based). While LOW is active, listen for new parts/lights arriving so respawned and
  streamed parts follow the same rule; restore everything when the player leaves.

### A4. Core toast hide race hides a newer toast early

- **File and lines:** `client/VillageReveal.luau:143-161` (`hide`), `168-203` (`show`, delayed hide
  at 203).
- **Why unacceptable:** every `show` schedules `task.delay(3.4, hide)` with no generation token,
  and `hide` schedules `task.delay(0.5)` that unconditionally sets `card.Visible = false` and
  `hiding = false`. If a second core toast arrives before the first hide finishes, the old delayed
  `hide` fades and closes the new toast; if a new toast arrives while `hiding` is true, `hide`
  returns early and stale timers still close the card. Core drops can arrive faster than 3.4 s.
- **Fix:** add a `toastToken`/generation counter. `show` increments it, resets `hiding = false`,
  and uses the token in every delayed callback; `hide` and its 0.5 s callback do nothing unless
  their token still matches the current one. Add a headless timing test for two toasts 1 s apart.

### A5. Card reveal skip handler leaks after an auto-ended reveal

- **File and lines:** `client/GirlCardsClient.luau:455-463` (`endReveal`), `491-503` (skip
  connection); auto-end at `483-489`.
- **Why unacceptable:** `skip` is only disconnected inside its own callback. When the reveal auto
  ends at `t > 3`, `endReveal` hides the cinema and disconnects `cinemaConn` but leaves the
  `InputBegan` skip connection alive. Every auto-ended reveal leaves another global click/space
  handler behind; the token check makes it mostly harmless functionally, but it accumulates
  handlers and work for the whole session.
- **Fix:** keep a `skipConn` variable next to `cinemaConn` and disconnect and clear it in
  `endReveal` (and before creating a new one in `playReveal`). Verify with a test that opens and
  auto-ends the reveal twice and confirms no extra handlers remain.

## B. Per-frame, repeated or wasted work

### B1. PlayerMoves probes vault and climb every frame while forward is held

- **File and lines:** `client/PlayerMoves.luau:175-238` (`probeVault`), `372-427`
  (`probeClimbWall`), `523-547` (per-frame calls in the `Heartbeat` at `796`).
- **Why unacceptable:** while simply holding forward, every Heartbeat calls `probeVault`
  (`524-525`): it allocates a new `RaycastParams` (`190`) and runs up to five `workspace:Raycast`
  calls (`194`, `198`, `211`, `219`, `226`) even with no jump intent. Then `540-541` calls
  `probeClimbWall` in the same frame: another `RaycastParams` (`387`), two more raycasts (`392`,
  `415`), and when a wall is hit a `pcall` around `part:GetBoundingBox()` (`407-410`). Walking
  around town with W held pays for this 60 times a second per client.
- **Fix:** call `probeVault` only on jump/vault intent while grounded and moving forward (the jump
  path already calls it at `254`), and cache one `RaycastParams` per character. Rate-limit
  `probeClimbWall` (for example 6-10 Hz, or only after a short forward-held delay and when close to
  a wall) and skip the bounding-box call unless the wall is actually being considered for climb.

### B2. ToolInput scans the character and rewrites tool properties every frame

- **File and lines:** `client/ToolInput.luau:33-47` (`equippedTool`), `155-213` (show
  functions), `226-242` (Heartbeat).
- **Why unacceptable:** the Heartbeat runs forever, calls `equippedTool()` every frame (iterating
  the character's children), then rewrites `light.Enabled` and `light.Brightness`,
  `camera.FieldOfView`, and `handle.Color` every frame even when nothing changed. This is steady
  wasted work on every client for three tools that only change on equip/unequip or a server
  attribute update.
- **Fix:** make this event-driven: react to `CharacterAdded`, character child added/removed,
  `ToolId` and `Tool` attribute changes, `Inventory` changes, and the existing
  `LanternOn`/`SpyglassOn`/`Blocking` signals. Cache the current tool and last rendered state so
  each property is written only when its value changes; remove the Heartbeat.

### B3. Dead foot IK loop plus an unwired foot IK module

- **Files and lines:** `client/HGFootIK.luau:117-126` (unconditional `RenderStepped`); flags named
  at `8-9`; `client/FootIK.luau` (module never required by any client script);
  `docs/FOOT-IK.md:71` ("Not wired in yet.").
- **Why unacceptable:** `HGFootIK` is a live client script path that connects `RenderStepped`
  forever, doing `workspace:FindFirstChild("HG_MoveRig")` and two `ReplicatedStorage` flag lookups
  every frame. Nothing in `src`, docs or tests ever sets `HG_RigIK` or `HG_FootIK`, so the loop
  can never do useful work. Separately, `FootIK.luau` is a second, different foot-IK
  implementation (`IKControl`) that no client requires, so the repo carries two dead or inert foot
  systems.
- **Fix:** remove/disable `HGFootIK` in the place (or connect nothing until a flag is true and
  stop when false) and delete the dead flag lookup; either wire `FootIK.start(character)` on
  `CharacterAdded` and `FootIK.stop` on removal per `docs/FOOT-IK.md`, or remove the module from
  the live client tree until it is scheduled.

### B4. Three world-motion loops and repeated full-workspace scans

- **File and lines:** `client/WorldMotion.luau:155-161` (`fullScan`), `350` (startup scan),
  `354-365` (Heartbeat; rescans full workspace after >50 studs of camera movement);
  `client/WorldMotionClient.luau:64-85` (startup scan), `131-181` (`collectCast` scans all
  descendants again, including every Humanoid model), `224-231` (Heartbeat ticks world and cast);
  `client/CreatureIdle.luau:17-42` (scan), `79-103` (Heartbeat), `105-111` (full rescan every 8 s).
- **Why unacceptable:** v678 already has 25,847 parts. Three separate client animation loops walk
  that tree repeatedly: `WorldMotion` rescans after every ~50 studs of movement,
  `WorldMotionClient` does a full scan at 3 s and another in `collectCast`,
  `CreatureIdle` rescans every 8 s. They also write overlapping targets: `WorldMotionClient` sways
  any part named `crown plate`, `canopy layer`, `hanging moss`, `banner` or `rope` (`71-73`),
  while `WorldMotion` sways plant models (`78-88`), and `WorldMotionClient` rotates any BasePart
  named `Head` under a Model (`78-81`, `104-105`) while NPC and creature loops also write
  HeadTurn/body CFrames (`CreatureIdle.luau:29-40`, `50-56`, `85-101`). Two writers with separate
  base CFrames on the same part can snap or fight instead of moving smoothly, and the repeated
  26k-part scans cause periodic hitches on phones.
- **Fix:** merge world, NPC and creature motion into one client controller with one cached list
  built once at startup and updated incrementally through `DescendantAdded`/removed and
  `CollectionService` tags. Use one slow tick (about 0.12 s). Do not rescan the whole workspace on
  movement or on an 8 s timer. Ensure each part is owned by exactly one motion list.

### B5. PickaxeJuice allocates a Sound per hit, prints every hit, and scans all parts per core pop

- **File and lines:** `client/PickaxeJuiceClient.luau:400-421` (new `Sound` per hit, destroyed
  after 1.2 s), `517-528` (`coreNear` scans `workspace:GetDescendants()`), `536-543` (called on
  every `CorePop`, retried after 0.2 s), `563` (debug `print` on every impact).
- **Why unacceptable:** every pickaxe contact, including held/touch taps, creates and destroys an
  Instance and writes a console line. Every dropped core walks all descendants of a ~25k-part
  workspace to find a `GemCore` within 6 studs, and can do it twice on the retry. This is
  hot-path allocation and tree scanning during the main mining loop.
- **Fix:** pool two sound instances on the character's root and reuse them by resetting
  `TimePosition`/`PlaybackSpeed` and calling `Play`; remove the `[Juice] event type` print or gate
  it behind an explicit debug flag. Tag `GemCore` parts with `CollectionService` (or use the
  CorePop payload/known core folder) and find the nearby core from that short list instead of
  `workspace:GetDescendants()`.

### B6. RushHud rewrites text every frame on RenderStepped

- **File and lines:** `client/RushHud.luau:99-114`.
- **Why unacceptable:** a once-per-second countdown runs on `RenderStepped`, reading several
  player attributes and calling `string.format` and writing `line.Visible`, `lineText.Text`,
  `spark.BackgroundColor3`, `carry.Visible` and `carryText.Text` every frame. That is wasted text
  layout work while the banner is open and attribute reads while hidden.
- **Fix:** connect `player:GetAttributeChangedSignal` for `Rush_Open`, `Rush_Left`, `Rush_Name`,
  `Rush_Carry` and `Rush_CarryText`; update only the affected label/frame. For the countdown,
  update when the integer second changes (or use one 0.25 s loop while open) instead of every
  frame.

### B7. GirlCompanions rebuilds every card and draws art twice on refresh; animation runs while hidden

- **File and lines:** `client/GirlCompanions.luau:72-74` (draws art in `makeCard`), `87-98`
  (`rebuildCards`), `100-108` (`refreshCardArt`), `112-115` (`refresh` calls both), `135-145`
  (refresh on every server change and respawn), `148-180` (`smoothed` keyed by card object,
  RenderStepped loop).
- **Why unacceptable:** every refresh destroys all card parts and GUIs, recreates them and draws
  CardArt once in `makeCard`, then clears each holder and draws the same art again in
  `refreshCardArt`. Server pushes and respawn trigger this whole cycle. The animation loop keeps
  processing cards even when `cardsOn` is false (line 127 only disables the GUI), and the
  `smoothed` table at `151-178` retains keys for destroyed card objects forever, so it grows with
  each refresh.
- **Fix:** build cards once per party slot and reuse them; update only changed ids/art in place and
  remove the duplicate `CardArt.draw` call. Reset or key the smoothed table by slot and clear it
  when a card is rebuilt. Return early from the RenderStepped handler when `not cardsOn` or when
  there is no root character.

## C. Phone, touch and visual defects

### C1. Fixed-width panels overrun a 320 px phone

`docs/UI-CONTRACT.md:33,38` locks a 296 px maximum HUD panel width at 320 px and a 44 px minimum
tap target (except the shared 100 x 26 close). These views are not covered by the current guarded
checks and break on a phone:

| file and lines | what is fixed | why unacceptable | concrete fix |
| --- | --- | --- | --- |
| `client/GearPanel.luau:50-52,79-81,128-129,149-166` | panel 352 x 336 anchored right at -16; tabs 96 x 30; FIT 74 x 22; bottom buttons 34 px high | panel starts 48 px off the left edge of a 320 px screen; every tab/FIT/action button is below the 44 px thumb floor | clamp panel width to `math.min(352, screenX - 24)` (296 at 320), wrap/scroll tabs, raise all tap targets to at least 44 px, add a 320 x 568 bounds and size test |
| `client/DeepWellClient.luau:87,143,219,274,444` | banner screen 600 x 440; pull buttons 264 x 62 at x 24/312; result card 380 x 470; GEAR 336 x 34; summary card 470 x 480 | main screen, result card and summary extend far past a 320 px screen; buttons are unreachable or clipped | use a 296 px max container with `UIScale` or a vertical scroll layout; reflow the two pull buttons vertically; size result/summary cards from viewport; test at 320 x 568 |
| `client/RushHud.luau:38-41,76-79` | announcement line 566 x 42 at x 12; carry line 430 x 38 at x 12 | 258 px and 122 px off the right edge at 320 width | set width to `UDim2.new(1, -24, 0, 42)` (and 38 for carry), wrap or shrink long text, test at 320 |
| `client/PickaxeJuiceClient.luau:485-489` | rare banner 520 x 54 | 100 px clipped on each side of a 320 px screen | clamp width to `math.min(520, screenX - 24)`, wrap or scale the text |
| `client/QualityClient.luau:87` | settings panel 320 x 132 | exactly fills a 320 px screen with zero margin and exceeds the 296 px rule | clamp to `math.min(320, screenX - 24)` and keep the label/value row inside |
| `client/VillageReveal.luau:41` | toast card 320 x 132 | touches both edges and exceeds the 296 px rule; text has no safe margin | clamp width to `math.min(320, screenX - 24)` and keep 12 px side margins |

### C2. Player-visible mojibake (`Â·`) in labels, signs and toasts

- **Files and lines:** `client/RushHud.luau:106`, `client/VillageReveal.luau:184`,
  `server/Claim.luau:237,491,648`, `server/GirlCards.luau:296`, `shared/CardArt.luau:542`.
- **Why unacceptable:** these live strings contain the literal two-byte text `Â·` instead of a
  separator, so players see garbled characters on the rush line, core toast, plot signs, card
  labels and card art. `GirlCardsClient.luau:446-447` already records the pass 130 rule that the
  middle dot rendered as two broken characters and switched to ASCII `-`; these sites regressed.
- **Fix:** replace each `Â·` with ASCII ` - ` (consistent with cards) or a correctly encoded
  single UTF-8 middle dot through the escaped deploy path; add a source guard test that fails if
  `Â` appears anywhere in `projects/hidden-gems-beta/src/**/*.luau`.

### C3. SprintBar seconds label is 11 px, below the 12 px floor

- **File and lines:** `client/SprintBar.luau:34` (`textSize = HudLayout.Font`), with
  `shared/HudLayout.luau:157` (`HudLayout.Font = 11`) and the locked font-size rule in
  `docs/UI-CONTRACT.md:40` (12 px minimum).
- **Why unacceptable:** the stamina seconds label beside the bar is 11 px on every phone, against
  the project's own locked minimum; the existing contract test only scans `BagClient` and
  `HudButtons`, so this file slipped through.
- **Fix:** set `CONFIG.textSize` to 14 (or at least `HudLayout.NoticeCrossFont` = 12) and widen
  `labelWidth` from 34 to fit; extend the UI contract font-size check to `SprintBar` and the other
  HUD text files.

## D. Open bugs and missing proof recorded across the last 20 commits

These are records the round 1 audit must not miss or silently re-report as new. `docs/MAP-AUDIT-20.md`
Round 1 starting points remains the main evidence base.

- **Commits that landed during this audit:** after this page was first drafted, `origin/main`
  gained `1ef6947` (Make the R6 pickaxe swing visible after the Animator) and `c5469fa` (Start
  MAP-AUDIT-20 round 1 and fix FootDust ownership guard) at 22:59 UTC. `c5469fa` posted the build
  chat's round 1 heading at 22:58 UTC and corrected `docs/SAVE-SAFETY.md`/`test_save_safety.py` so
  `FootDust` is no longer a stale test red. The earlier game-code commits in the window are
  `7e72165` (movement upgrade, C stance key, real R6 avatar), `7b73242` (R6 pickaxe rest grip and
  shoulder C0 swing), `32ecee6` (fresh-player first two minutes plus a headless audit test), and
  the lint sweep `f8950ea`; the rest are docs, tests, save records, board/claim tooling and
  capture-reference corrections.
- **Movement, C stance and real R6 avatar (`7e72165`, 22:45):** `MoveClip.UPGRADE` is on, C
  cycles stand/crouch/prone in `PlayerMoves`, and `BlockyBody` loads each player's real R6
  appearance. Repo evidence is headless tests (`test_movement_upgrade.py`,
  `test_blocky_body.py`, `test_c_stance_key.py`); no Play or Studio proof/capture is recorded in
  the repo. `docs/OPEN-LOOSE-ENDS.md:44` (and `docs/PARKOUR.md:110`) still says Parkour is not
  wired, but `PlayerMoves.luau:553` now calls `Parkour.step`; treat that row as stale and verify
  in Play.
- **Pickaxe arm (`7b73242`, 22:21; `1ef6947`, 22:55):** `7b73242` adds a regression test for the R6
  rest grip and shoulder C0 swing; `1ef6947` then makes the swing visible by stopping `MoveFeel`
  from resetting `Right Shoulder.C0` while idle or carrying a tool and writing the R6 shoulder
  `Transform` from `BindToRenderStep` after the Animator. `shared/PickaxeMotorChain.luau:55` still
  has `ENABLED = false` and `docs/PICKAXE-SWING-BLOCKER.md:121-126` (pass 159) still records the
  motor chain not moving the arm; the build chat's round 1 heading at 22:58 says there is no
  Studio/Play clip in this workspace yet, so the visible chop and R6 avatar still need Play proof.
  Round 1 should verify that fix, not report the old frozen arm as unseen.
- **Fresh-player first two minutes (`32ecee6`, 21:44):** fixes the starter rock hidden core, the
  starter core tier/grade (Tier 1, grade I), the TAKE `Pickup` remote, and the free Wood Pickaxe
  left in Backpack for an existing character. Evidence is the 1,077-line headless
  `scripts/test/test_first_two_minutes_audit.py`; no Play run is recorded. `docs/PLACE-CONTRACT.md:54`
  still says `bare-hands-mine` is "not saved in the place yet" (pass 313), so check the saved
  place before closing that row.
- **v683 save state (`e7ee3fb`, `3182942`, `dfb2576`, `acf3ccc`):** BETA v683 was saved at 21:01
  and confirmed at 21:38 UTC; published stays v681. Four `HG_Cast` townsfolk are restored, and the
  two travel doors are runtime-built in `Workspace.HG_TravelDoors` at `(4022, 0.6, 802)` and
  `(4022, 0.6, 816)`, each with a `TravelPrompt`. The v683 proof frames named
  `captures/cast-restore-*.png` are not in this repo; only old v393/v394 snapshots exist.
- **Lint state (`f8950ea`, 22:02; `c5469fa`, 22:59):** all 61 findings in our files were fixed; 36
  findings remain in Boofy's read-only files and are listed on `BOARD-BUFFY.md` (do not reassign
  them). `c5469fa` cleared the stale `FootDust` row in `docs/SAVE-SAFETY.md` and
  `test_save_safety.py` (Boofy's notes say `FootDust` is ours alone). Remaining known repo reds
  that are not map faults: `test_ui_contract` font-size row (`HudButtons` 11 px) and
  `test_every_push_posts` historical heading misses; `test_backward_walk` is skipped because the
  v635 snapshot is missing (`baseline/movement-v635` contains only `README.md`).
- **Missing proof and captures:** `captures/p90/07-cards.jpg`, `captures/p148/bar.jpg`, the p155
  pose pictures, `captures/p159`, the v683 `cast-restore-*.png` frames, v678/v683 before/after
  map pictures, a current part snapshot, draw-call/triangle numbers and the v635 snapshot are all
  absent. The fixes in `1e57ec0`, `3fe9b30`, `9469eae`, `e18e2f6`, `3f3dfb1` corrected references
  in docs, not missing images. Do not cite those images as evidence.
- **Map faults already on record (from `docs/MAP-AUDIT-20.md` and prior map sweeps):** tree
  canopy fixed in code but open until the owner's eyes, with 23 Layered leftovers and the
  `crownSpot` caveat; W02 spawn floats 108 studs above the floor and sits inside a rock face; eight
  inert W02 warps; W03 stale `BuildState` and empty `Terrain_HG`; leftover unanchored
  `Mundane_Lion` and duplicate W02 Sway/mesh/build modules; 18 locked place-contract rows with
  ten of twelve evidence rows having no capture; W02/W03 `OreNodes.start()` exception pending an
  owner ruling; card UI gaps (58 x 70 actual vs 72 x 88 target, 9 px rarity word and 13 px name,
  same gold frame for all rarities); mine floor fault near the seams remains parked and must not
  be changed under this audit.
- **Open loose ends where the sweep and current code disagree:** `docs/OPEN-LOOSE-ENDS.md:40`
  says Verdant/Gale/Radiant have `wired = false`, but `shared/Ultimate.luau:46,54,62,70,85,97` has
  all six families `wired = true` and `docs/PLACE-CONTRACT.md:32` locks six wired. The Parkour row
  above is likewise stale. Still open by code check: `PickaxeMotorChain.ENABLED = false`;
  `Config.savePlots = false` / plot persistence; `Save.leave` and `Save.flush` exist at
  `server/Save.luau:280,290` with no caller in `src`; `Landing.start`/`Landing.client` exist at
  `shared/Landing.luau:206,263` with no caller in `src` and `docs/LANDING.md:85` says not wired;
  WalkClip parked; stale Roster comment; LocomotionSet ground-speed recheck; v635 snapshot owed.
  Boofy's six open items (PARTY/MAP SOON buttons, SOON icon, HUD atlas placeholder, `ICON_IMAGE`
  placeholder, beetle/rope assets) and Master's four blocked items (chibis/card art/mine parked,
  Config PROPOSED values, performance overlay numbers, publish/rejoin proof) are recorded in
  `docs/OPEN-LOOSE-ENDS.md` and must not be counted as new round 1 regressions.
