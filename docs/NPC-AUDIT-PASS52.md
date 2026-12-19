# NPC Audit Pass 52 (TEST ONLY)

Pass 51 closed on main at `51e6c6661`. This pass started on `51e6c6661`. Fix/tests commit `5457c4811`. Origin/main `24eb0380c` (map audit pass 53 and card audit pass 54) was merged keeping both sides in `453041fcf`; final count mirror `9669` on the merged tree (9649 from origin plus 20 pass 52 tests).

20 fresh fail-first TEST ONLY rounds on boot-time, leave and server-trust safety in `People`, `TownFolk`, `DeepWell`, `NpcTalk`, `TalkBox` and `Guidance`. TEST ONLY, 0 Studio Play frames, no Studio writes, no save, no publish. Merges and final count recorded after fetch.

## Rounds

1. **People walkLoop leaves the old tracked entry on a repeated route.** Fault: A second walkLoop on the same model added a duplicate tracked entry, so two movement updates and table growth ran for one NPC. Fix: People.walkLoop calls untrack(model) before inserting its entry.
2. **People join hooks leak and are unguarded.** Fault: Each join connected CharacterAdded outside pcall and never dropped the connection when the player left. Fix: One hook per player is stored in characterHooks, connected in pcall and disconnected on PlayerRemoving.
3. **People.place builds raycast params unguarded at boot.** Fault: RaycastParams creation and field writes outside pcall could stop placement at boot. Fix: place wraps params creation and fields in pcall and returns nil quietly on failure.
4. **TownFolk late People sibling errors at boot.** Fault: WaitForChild('People', 5) timed out to nil and require(nil) threw red at boot. Fix: TownFolk stores PeopleModule, requires only when present and start returns nil quietly when People is missing.
5. **TownFolk wrong-class holder is destroyed or indexed.** Fault: An existing non-Folder TownFolk object was destroyed, and a failed folder create left a nil holder used later. Fix: start checks holder IsA Folder and stops quietly on wrong class or nil folder.
6. **DeepWell zero-player control invoke has no first player.** Fault: On a fresh empty server the control probe indexed GetPlayers()[1] and used a nil player for Pull, Seed and State. Fix: OnInvoke resolves a real player, refuses Pull with no player and returns 0 for Seed and State when empty.
7. **DeepWell second start duplicates remotes and connections.** Fault: Calling start twice recreated remotes and added duplicate PlayerAdded, PlayerRemoving and save loops. Fix: A started flag makes a second start return the live module.
8. **DeepWell leave save error blocks table cleanup.** Fault: PlayerRemoving called saveProfile unguarded, so a save error could skip clearing profile and cooldown tables. Fix: PlayerRemoving wraps saveProfile in pcall and clears every per-player table inside pcall.
9. **DeepWell PlayerAdded load errors into dispatch.** Fault: PlayerAdded called load directly, so a bad profile load threw into server dispatch. Fix: PlayerAdded calls pcall(load, player) before sending the open state.
10. **DeepWell shared and sibling waits are unbounded.** Fault: Shared, Config, Wallet and People waits had no timeout and nil require paths at boot. Fix: Shared waits 10 s, Config 5 s with an economy fallback, Wallet and People wait 5 s and require only when present.
11. **DeepWell Pull remote trusts client player and count.** Fault: Pull OnServerInvoke accepted any player value and any count type before state work. Fix: OnServerInvoke rejects a non-Instance player and any count other than nil, 1 or 10 before pull work.
12. **NpcTalk leaving player leaves stale user attribute.** Fault: PlayerRemoving cleared hold and last line but left HG_TalkUserId behind on the NPC. Fix: PlayerRemoving clears HG_TalkUserId in guarded pcall beside the hold clear.
13. **NpcTalk close remote trusts any action type.** Fault: OnServerEvent compared action to closed without checking it was a string. Fix: The handler ignores nil players and non-string actions before the closed branch.
14. **NpcTalk leaving player keeps return attribute after endTalkFace.** Fault: After endTalkFace set HG_TalkReturn the leaving handler did not clear it. Fix: PlayerRemoving clears HG_TalkReturn in pcall after endTalkFace.
15. **NpcTalk click and prompt handler uses a nil player.** Fault: clickSpeak wrote player.UserId and state when an event delivered no player. Fix: clickSpeak returns at the top when player is nil before any state write.
16. **TalkBox shared HUD waits are unbounded.** Fault: Shared, HudLayout and CloseButton waited with no timeout, and a missing module errored at boot. Fix: Waits are bounded at 10 s and 5 s and the script returns {} quietly when either module is missing.
17. **TalkBox missing PlayerGui still builds a screen.** Fault: build parented the screen to playerGui even after the wait timed out to nil. Fix: build returns before creating the screen when playerGui is nil.
18. **Guidance join and leave callbacks are unguarded.** Fault: PlayerAdded and PlayerRemoving ran record, publish and setPrompts with no pcall, so one error could skip clearing leaving state. Fix: Join work is wrapped in pcall; leave clears state, loaded and retry tables in pcall, then calls pcall(setPrompts).
19. **Guidance wired table keeps dead prompts.** Fault: setPrompts removed dead prompts from the prompts list but left them in wired, growing the table on rebuilds. Fix: setPrompts clears wired[prompt] when it removes a dead prompt.
20. **Guidance talkDone and accept error on a nil player.** Fault: talkDone and accept called record with any player value, so nil or non-Instance input could error before returning. Fix: Both functions return false at the top for a non-Instance player.

## Checks

- Fail-first on pre-fix HEAD `51e6c6661`: `Ran 20 tests in 0.005s FAILED (failures=20)` in a detached pre-fix worktree (`captures/npc-audit-pass52/fail-first.log`).
- Focused pass 52: `Ran 20 tests in 0.004s OK`.
- All NPC suite: `Ran 1052 tests in 0.931s OK (skipped=172)`.
- Stale pins refreshed: `test_npc_pass27_round20` and `test_npc_pass29_round19` now expect `pcall(load, player)` and the guarded save inside PlayerRemoving while keeping the same guard intent.
- Map pass 52 wait pins: 5 tests OK.
- BETA and map copies of `TalkBox`, `NpcTalk`, `People`, `TownFolk` and `DeepWell` are byte-identical with `cmp`; `Guidance` carries the same pass 52 changes in both copies and keeps its map place block and Lost Meridian override.
- `proof_ledger.py --check`: clean; `queue_check.py`: `QUEUE OK`; heading/count tests: see merge update. No Luau binary on this VM, so runtime Luau pins skip.
- TEST ONLY, 0 Studio Play frames, no Studio writes, no save, no publish. `SAVE-LOCK.md`, Boofy 13 read-only files, protected `Pickaxe.luau`, `Tools.luau`, movement and mine untouched. Outfits untouched.
- People warn calls are kept because old tests pin the exact quiet pcall-wrapped strings; they only fire on malformed config or failed R6 rig, not on a normal fresh boot, so normal Play boot has no People warning.

## Owed on TahaLaptop Studio Play

1. Fresh server boot with zero players, then join straight away: Output shows no red error or nil-player error from DeepWell control, People or TownFolk; leave and rejoin and confirm Output stays clean.
2. Fresh Play boot on the real place: verify NPCs, TownFolk, DeepWell remotes and quest prompts appear without hanging on a missing wait, and no duplicate Talk or quest prompt appears after several joins and leaves.
3. Leave mid-talk, mid-walker route and mid-guidance step: no error, no stuck NPC hold/facing/return timer, and a rejoin shows fresh prompts and guidance state.
4. Server trust: a normal player cannot skip a guidance step, force a talk, or change another player state; a malformed close action or bad Pull count does nothing or returns bad request.
5. Repeated joins and leaves: walkers keep their route without duplicate movement, no prompt duplicates appear, and NPC scripts stay stable over several cycles.
6. Confirm normal fresh Play Output has no debug warn noise; malformed fallback warnings stay quiet and guarded.
