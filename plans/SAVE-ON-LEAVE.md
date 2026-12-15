# SAVE-ON-LEAVE - wire `Save.leave` and `Save.flush` in the boot

> **Before you start:** read [docs/WORKTREE-SYNC.md](../docs/WORKTREE-SYNC.md) and sync this worktree to `origin/main`.

## 1. What is missing
- File: `projects/hidden-gems-beta/src/server/Save.luau`. `Save.leave(player)` is lines **280-288**; `Save.flush()` is lines **290-298**. Nothing in `src` calls either, and no `BindToClose` exists in the beta tree.
- This repo's `Save.luau` has **no `Save.start`** and nothing calls one; sessions start lazily in `Save.load`/`Save.profile` (lines 119-152). The captured place boot `projects/hidden-gems-beta/extracted/village/scripts/38_ServerScriptService__BetaServer__Boot.luau` requires Save at line 16, calls `Save.load`/`Save.push` on `PlayerAdded` at 32-43, and has a `PlayerRemoving` at 46-48 calling `Save.save(player)`, not `Save.leave`. In the live place edit `ServerScriptService/BetaServer/Boot` (the repo `src/server` has no `Boot.luau`). If the live place has a `Save.start`, put these lines there after its `PlayerAdded` hook instead.

## 2. Exact lines to add
In `Boot`, after `local Save = require(...)`, **replace** the existing `PlayerRemoving` block at lines 46-48:
```lua
Players.PlayerRemoving:Connect(function(player)
	Save.leave(player)
end)

game:BindToClose(function()
	Save.flush()
end)
```
- Pass the event's `player` into `Save.leave(player)`; do not leave it out. Both handlers may yield in their own thread, so call directly. In `BindToClose`, call `Save.flush()` directly: it yields until `sessions` is empty, which holds the server open. Do not wrap it in `task.spawn`; returning early stops the wait.
- If `BindToClose` yields too long: Roblox waits at most 30 s total for all bound callbacks, then shuts the server down anyway. Any unfinished save is cut and `pending` retries do not land. `Save.flush` prints `[Save] server closing with a write still pending: <key>` for those, but does not await them.

## 3. What must not change
- The revision guard: `saveRevision`, `s.expected`, `attempt` (lines 183-202) and the conflict branch (230-235).
- The retry worker: the 5 s loop and `pending` (lines 246-278).
- The profile shape: `blank` (75-87) and `hydrate` (96-117), including unknown fields.
- `Save.load` (lines 119-150): `UseCache = false`, the `closing` check and the Studio preview fallback.
- The key: `Config.save.keyPrefix .. player.UserId` (line 126). Do not keep a second `PlayerRemoving` calling `Save.save`.

## 4. Proof
- On leave with no action save, the log must show `[Save] wrote profile for <name> cores=<n> shards=<n> glimmer=<n> lumen=<n> pick=<n>` (existing line 227) and `saveRevision=<new GUID>`. The new revision must differ from the old one.
- Rejoin the same account and wait for `HG_SaveState == "ready"`: `W_Shards` and `BETA_Cores` must match the leave numbers; `Save.load` uses `UseCache = false`, so the join reads the store directly.

## 5. Headless test to add
Add a no-DataStore test that loads the same two-listener wiring used by Boot with stub `Players.PlayerRemoving`, `game.BindToClose`, `Save.leave` and `Save.flush`. Fire `PlayerRemoving` with a fake player and assert `leaveCalls == {fakePlayer}`; fire `BindToClose` and assert `flushCalls == 1`. Fire both again and assert no duplicate calls or leaked listeners. Run it headless without Roblox.
