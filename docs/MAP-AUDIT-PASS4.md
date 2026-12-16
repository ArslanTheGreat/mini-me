# MAP-AUDIT-20 pass 4 plan (2026-12-16)

**Status: CLOSED OUT; NO ROUND IS DONE.** 17 of 20 rounds (3, 5 to 20) are fixed with tests only
and wait on their Studio Play frames; the Save.flush BindToClose loose end is wired once from
`VillageCavern.start()` through `Save.bindShutdown()` (tests only, needs Play proof). Rounds 1 and
2 were skipped because they still sit in Boofy's read-only files (`GuidanceHud`, `FieldBag`,
`Shop` UI); round 4 was also kept on the earlier pass 4 skip list even though its files are not on
the read-only list, so it stays open for pass 5. Proof is `TEST ONLY` for all 17 fixed rounds, with
no real Play frame in this repo, and no round is marked done.
No game code and none of Boofy's 13 read-only files (`HudLayout`, `HudButtons`, `HudClient`,
`VillageSnipeHud`, `Shop`, `Outfitters`, `FieldBag`, `HudNotices`, `BagClient`, `Config`,
`GuidanceHud`, `WalletHud`, `Boot`) will be edited by this side. Read-only files listed below are
named only because they own that fault for Boofy's side.

Rounds 1 to 5 take the top five open faults from `docs/MAP-AUDIT-PASS3.md` in its order. Rounds 6
to 20 are real faults found by reading the beta source at commit `fb1fec4`. Each round names one
fault only. Every round is marked `NEEDS PLAY` only if no real fault can be named; no round below
needs that mark.

**Loose end wired (2026-12-16 14:00 UTC):** `Save.bindShutdown()` registers one `game:BindToClose`
callback that calls `Save.flush()`, and `VillageCavern.start()` calls it once. Test only; needs a
Studio Play proof of a refused write surviving close.

| round | fault to fix | owner file | how it gets proven |
| --- | --- | --- | --- |
| 1 | 320 px guide prompts and FieldBag overlap: `GuidanceHud` builds 566 px panels off the right edge and FieldPanel/QuestPanel overlap by 78 px, and none closes when FieldBag opens. | `client/GuidanceHud.luau`, `client/FieldBag.luau` (Boofy-side read-only; our side does not edit) | both: Studio Play frame at 320 px with daily tasks visible and FieldBag open, plus a source test for the width clamp and one-panel close when Boofy lands the fix. |
| 2 | Bag full and sell flow absent: `MiningService.addCores` has no capacity cap and `CuttingHouse.cut` has no sell action. | `server/MiningService.luau` (cap/refusal if the agreed design asks for it); read-only `client/FieldBag.luau` and `server/Shop.luau` UI on Boofy side | both: code test for the chosen capacity/refusal and sell transaction, plus a Studio Play frame of the full-bag state and sell result on a 320 px phone. |
| 3 | Respawn pickaxe hand-back takes about 0.8 s: `ToolOwn` waits 0.6 s then 0.2 s before equipping, so a respawned player can tap bare-handed. | `server/ToolOwn.luau` (timing); `client/PickaxeClient.luau` if a client queue/recheck is chosen | both: code test for hand-back timing and queued tap, plus a Studio Play frame with a respawn and an immediate tap showing the pickaxe back before the first swing. |
| 4 | Panel double-tap races outside Deep Well: GearPanel row FIT/EQUIP BEST/TAKE ALL OFF and GirlCards party swaps have no in-flight lock or revision guard, so a late reply can overwrite newer state or status. | `client/GearPanel.luau`, `client/GirlCardsClient.luau` | both: code test with overlapping taps and out-of-order replies showing one transaction and the newest reply wins, plus a Studio Play rapid double-tap frame/status showing only one spend or swap. |
| 5 | Talk box not closed by FieldBag: `TalkBox.panelOpen` checks only `HG_Bag`, `HG_Gems` and `HG_Shop`, so opening FieldBag while talking leaves the talk box and its saved-WalkSpeed freeze active under the bag. | `client/TalkBox.luau` | both: code test that FieldBag/`_G.HG_bagOpen` closes the box and restores WalkSpeed, plus a Studio Play frame where the talk box closes when FieldBag opens and the player can walk. |
| 6 | Deep Well paid pulls have no server-side per-player busy lock or cooldown: two overlapping `pull`/`pullMany` calls can both spend Shards. | `server/DeepWell.luau` | code test: two overlapping calls spend once, the second returns a busy/refusal result, and balance/pity change once. |
| 7 | Duplicate-pull refund is dropped: `rollOnce` adds `DUPLICATE_REFUND` to `p.dust`, then `push` overwrites `p.dust` with `walletShards(player)` and the Wallet is never credited. | `server/DeepWell.luau` | code test: force a duplicate roll and assert the Wallet balance, `DW_Shards` attribute and returned `dust` all include the refund. |
| 8 | Failed Deep Well load overwrites saved data: a `GetAsync` error leaves `blank()` in `profiles`, then the 60 s/`PlayerRemoving` `saveProfile` writes blank collection and pity over the saved record. | `server/DeepWell.luau` | code test: simulate a `GetAsync` failure and assert no blank `SetAsync` overwrites the key and the profile is not saved as a fresh record. |
| 9 | Shutdown drops a refused save: `Save.flush` only prints `pending` keys after sessions leave and never retries or waits for those snapshots before the server closes. | `server/Save.luau` | code test: place a refused write in `pending`, run `Save.flush`, and assert the pending snapshot is retried/awaited before flush returns. |
| 10 | Carried heavy core vanishes on respawn: the carry loop destroys the core part and clears `carrier[player]` when the character changes, without `CoreReward` or a drop. | `server/SeamRush.luau` | both: code test that death/respawn banks or drops the carried core exactly once, plus a Studio Play frame carrying a core through death and showing the reward/drop after respawn. |
| 11 | Girl gear is never saved: `GirlGear` keeps `inventory` and `outfits` only in module tables and clears them on `PlayerRemoving`, so dropped and fitted items vanish on rejoin or restart. | `server/GirlGear.luau` | both: code test save/load round trip of bag items and fitted outfits, plus a Studio Play rejoin frame showing the same fitted piece after leaving and rejoining. |
| 12 | Daily task progress and paid flags are lost on rejoin: `seamBroke`, `creatureDown`, `sweepCheck` and `payDaily` change `daily` counts/`slot.paid` without `stash`, and `publish` never saves. | `server/Guidance.luau` | both: code test that daily progress and a paid flag survive profile save/load, plus a Studio Play rejoin frame showing the daily line still marked paid. |
| 13 | Full-screen collection and reveal stay open on respawn: `GirlCardsClient` has `ResetOnSpawn = false` and its `CharacterAdded` handler never hides `page` or `cinema`. | `client/GirlCardsClient.luau` | both: code test that `CharacterAdded` hides both full-screen frames, plus a Studio Play frame dying with the collection page open and showing the HUD after respawn. |
| 14 | Stale respawn character wins the hit-juice bind: `PickaxeJuiceClient.CharacterAdded` waits 0.6 s then calls `watchCharacter(character)` with no `player.Character == character` check, so a fast second respawn binds the old dead rig and overwrites `state.character`. | `client/PickaxeJuiceClient.luau` | both: code test with two characters where the older delayed handler does nothing, plus a Studio Play fast-respawn frame/log showing hit juice only on the current rig. |
| 15 | Reveal and bulk summary overlap: `endPull()` runs as soon as the pull reply returns while the 3.5 s reveal-hide timer is still pending, so starting PULL x10 opens the summary over the visible reveal card. | `client/DeepWellClient.luau` | both: code test that starting a pull hides/cancels the old reveal before showing summary, plus a Studio Play frame of PULL x1 followed quickly by PULL x10 showing only the summary. |
| 16 | GearPanel and Deep Well can be open together: Deep Well's GEAR button fires `GearOpen` while `DeepWellGui` stays visible, and `GearPanel` shows its panel without closing Deep Well. | `client/GearPanel.luau`, `client/DeepWellClient.luau` | both: code test that opening one closes the other, plus a Studio Play frame showing only GearPanel after pressing GEAR inside Deep Well. |
| 17 | Deep Well ready toast hides early: the Ready handler starts a 4 s fade loop with no token or cancel, so a second Ready event gets its new toast faded and hidden by the first event's delayed loop. | `client/DeepWellClient.luau` | both: code test firing two Ready events inside 4 s shows the toast for the full second window, plus a Studio Play frame/harness with two Ready events. |
| 18 | Rare-drop banner hides early: `PickaxeJuiceClient.showBanner` uses untokened delay timers, so a second banner inside the first banner window is hidden by the first banner's delayed fade/hide. | `client/PickaxeJuiceClient.luau` | both: code test firing two banners inside `bannerSeconds` shows the second for its full window, plus a Studio Play frame of two rare drops in quick succession. |
| 19 | 320 px RushHud lines clip: `RushHud.clampedWidth` falls back to 1280 when the camera is nil and listens only to the camera present at load, leaving `RushLine` 566 px and `CarryLine` 430 px off the right edge on a 320 px phone after a missing or replaced camera. | `client/RushHud.luau` | both: code test 320 px fallback and camera replacement resizing both lines inside the screen, plus a Studio Play frame of the Rush line and Carry line at 320 px. |
| 20 | GearPanel status overlaps its buttons at 320 px: `status` has a fixed 18 px height, `TextWrapped = true` and starts at y 330, while the bottom button row starts at y 354, so the default status line wraps into the buttons on the 296 px panel. | `client/GearPanel.luau` | both: code test layout arithmetic keeps the wrapped status above y 354 at 320 px, plus a Studio Play frame of the GearPanel at 320 px showing the status clear of the bottom buttons. |

## Pass 4 rules

- Status: no round is done; a fixed round stays test-only until the Studio Play proof named for it lands.
- One fault per round; no vague map-wide item.
- Start after the movement cycle on the R6 rig ends (queue NEXT item 1). If any round's source
  fault is gone by then, mark that round `NEEDS PLAY` and let the PC chat fill it with a real
  Play finding.
- No round counts as done from a source read alone. Each round uses the proof named above; UI,
  timing and respawn rounds need the Studio Play frame as well as the code test.


## Pass 4 close-out (2026-12-16 15:15 UTC)

**Counts:** 20 rounds planned; 17 fixed (3, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20); 3 skipped (1, 2, 4); 0 marked done; 17 `TEST ONLY`; 0 real Play frames. The loose end `Save.bindShutdown` is wired and also `TEST ONLY` (commit `eda7d5e`).

**Skipped rounds:** Round 1 still sits in Boofy's read-only `GuidanceHud` and `FieldBag`. Round 2 still needs Boofy's read-only `FieldBag` and `Shop` UI. Round 4 was kept skipped by the earlier pass 4 skip list; `GearPanel` and `GirlCardsClient` are not on Boofy's read-only list, so this is an open fault for pass 5, not a fixed round.

**PC chat Play frames still owed:** the PC chat still owes Play frames for rounds 3, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17 and 18. Rounds 19 and 20 are also `TEST ONLY` with no frame in this repo and need Play frames too. No frame is invented here.

| round | fault | fix | commit | proof |
| --- | --- | --- | --- | --- |
| 1 | 320 px guide prompts and FieldBag overlap; `GuidanceHud` builds 566 px panels off the right edge, FieldPanel/QuestPanel overlap by 78 px and none closes when FieldBag opens. | SKIPPED: still in Boofy's read-only `GuidanceHud` and `FieldBag`. | none | SKIPPED |
| 2 | Bag full and sell flow absent: `MiningService.addCores` has no capacity cap and `CuttingHouse.cut` has no sell action. | SKIPPED: still needs Boofy's read-only `FieldBag` and `Shop` UI. | none | SKIPPED |
| 3 | Respawn pickaxe hand-back waited 0.6 s then 0.2 s before equipping. | `ToolOwn.handBack` waits only a frame for the humanoid and Backpack, then syncs and equips at once, and stops if the character changes. | `1b6e849` | TEST ONLY |
| 4 | Panel double-tap races outside Deep Well: GearPanel row FIT/EQUIP BEST/TAKE ALL OFF and GirlCards party swaps had no in-flight lock or revision guard. | SKIPPED: kept on the earlier pass 4 skip list; files are not in Boofy's read-only list, so still open for pass 5. | none | SKIPPED |
| 5 | Opening FieldBag while talking left the talk box and its saved-WalkSpeed freeze active under the bag. | `TalkBox` checks `_G.HG_bagOpen` and the FieldBag ScreenGui, closes the box and catcher, clears prompt text and gives the saved walk speed back. | `361186b` | TEST ONLY |
| 6 | Deep Well paid pulls had no server-side per-player busy lock or cooldown. | `DeepWell` adds `PULL_COOLDOWN = 0.5`, busy and nextPullAt tables, and one `paidPull` wrapper for pull and pullMany. | `6c222d5` | TEST ONLY |
| 7 | Duplicate-pull refund was overwritten by `push` and never reached the Wallet. | The duplicate branch credits `Wallet.add` once and stops writing `p.dust` directly; `push` mirrors the Wallet balance. | `c67beab` | TEST ONLY |
| 8 | Failed Deep Well load left `blank()` in profiles and saved blank data over the record. | `DeepWell` marks the player unsafe on a failed or non-table load, skips saves while unsafe, and clears the mark on PlayerRemoving. | `72e7ead` | TEST ONLY |
| 9 | Shutdown flush only printed pending keys and never retried refused saves before close. | `Save.flush` retries and awaits every pending snapshot through one revision-guarded helper and keeps pending values if the store still refuses. | `0d4d833` | TEST ONLY |
| 10 | Carried heavy core vanished on death or respawn without reward or drop. | `SeamRush` banks the core once through `bankHeld` on Humanoid.Died, on a character change in the carry loop, or at the shop. | `6c8b834` | TEST ONLY |
| 11 | Girl gear was never saved; inventory and outfits lived only in module tables and cleared on leave. | `GirlGear` writes plain `profile.gear` inventory and outfits on changes and PlayerRemoving and loads them on join. | `f0830e7` | TEST ONLY |
| 12 | Daily task counts and paid flags were lost on rejoin. | `Guidance` stashes the profile when daily counts change, when payDaily marks a slot paid, and when publishDaily resets a window. | `66228cc` | TEST ONLY |
| 13 | Full-screen collection page and reveal stayed open on respawn. | `GirlCardsClient` hides the collection page and calls `endReveal()` at the top of CharacterAdded before the 0.6 s wait. | `63ac412` | TEST ONLY |
| 14 | A delayed CharacterAdded bound the old dead rig after a fast respawn. | `PickaxeJuiceClient` checks `player.Character == character` in watchCharacter and in the delayed CharacterAdded handler. | `0c3cd18` | TEST ONLY |
| 15 | Reveal card and bulk summary overlapped during a quick PULL x1 then PULL x10. | `DeepWellClient` hides the summary and old reveal when a pull starts, closes the summary before a single reveal, and closes the reveal before a bulk summary through `hideReveal()`. | `2254572` | TEST ONLY |
| 16 | GearPanel and Deep Well could stay open together. | GearPanel listens to `DeepWellOpen`, the K key opens through `GearOpen`, and DeepWellClient closes itself on `GearOpen` and fires `DeepWellOpen` before showing. | `2b44112` | TEST ONLY |
| 17 | A second Ready event had its toast faded and hidden early by the first event's 4 s fade loop. | `DeepWellClient` gives each Ready event a `readyToken` and checks it before the delayed fade, on each fade step and before hiding. | `4e98968` | TEST ONLY |
| 18 | A second rare-drop banner arrived inside the first window and was hidden early. | `PickaxeJuiceClient` queues banners with `bannerQueue` and `bannerBusy`; the next banner starts only after the first hides. | `b03dcea` | TEST ONLY |
| 19 | 320 px RushHud lines clipped after a missing or replaced camera because width fell back to 1280 and only the load-time camera was tracked. | `RushHud` falls back to 320 px and rebinds its ViewportSize listener on CurrentCamera changes, running layout at load and on each change. | `d5b3f4f` | TEST ONLY |
| 20 | GearPanel status wrapped into its bottom buttons at 320 px. | `GearPanel` gives status a 54 px top-aligned truncated box at y 330 and moves both bottom buttons to y 392 in a 456 px panel. | `d393dcf` | TEST ONLY |

### Five worst faults for pass 5

1. **Round 1 guide prompts and FieldBag overlap at 320 px** (`GuidanceHud`, `FieldBag`; Boofy read-only): 566 px panels run off the edge, FieldPanel and QuestPanel overlap, and none closes when FieldBag opens.
2. **Round 2 bag full and sell flow absent** (`MiningService`, `CuttingHouse`; Boofy read-only `FieldBag` and `Shop` UI): `addCores` has no capacity cap and `cut` has no sell action.
3. **Round 4 panel double-tap races outside Deep Well** (`GearPanel`, `GirlCardsClient`): row FIT/EQUIP BEST/TAKE ALL OFF and party swaps have no in-flight lock or revision guard, so a late reply can overwrite newer state or spend twice.
4. **`Save.leave` is never connected to `Players.PlayerRemoving`**: a normal player leave never triggers the immediate save path; `Save.leave` exists but no server script calls it outside `Save.flush`.
5. **Landing rules are not wired**: `Landing.start` and `Landing.client` exist in `shared/Landing.luau` but no server or client script calls them, so landing tiers, fall damage and health flash never run.
