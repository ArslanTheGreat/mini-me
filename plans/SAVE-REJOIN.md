# SAVE-REJOIN - the one job we cannot do yet, made ready

> **Before you start:** read [docs/WORKTREE-SYNC.md](../docs/WORKTREE-SYNC.md) and sync this worktree to `origin/main`.

**Why this page exists.** Rejoin persistence is the only item on the "next three" that needs something we
do not have: a published place. This page reads the code we have, the two ways Roblox loses a save, the
steps a real test needs, and the one small change that makes the test worth running. Nothing here is a
save, a publish or a game change. Read on 2026-12-14.

**The short answer.** `server/Save.luau` already does the hard half: it reads before it writes, it carries
its own revision and refuses to overwrite a newer profile, it never drops a refused write, and it will not
write while a profile is still loading. What it does **not** have is a session lock, and — the fault this
page found — **nothing ever calls `Save.leave` or `Save.flush`**, so a player's last changes are only
saved if some action happened to save them.

---

## 1. What `server/Save.luau` does now, line by line

The file is 317 lines. The revision guard is named **`saveRevision`**: the profile carries it, the session
holds its own copy in `s.expected`, and the write refuses when the store's value is not that copy.

| lines | what it does |
| --- | --- |
| 1-11 | The header states the three rules the module follows: the server owns the profile, every DataStore call is guarded with a fallback, and a failed write is kept and retried, never thrown away. It also says the profile carries a saved revision so an older session cannot write over a newer one. |
| 18-19 | `closing` (the server is shutting down) and `studioTest` (Studio with the `HG_IsolatedReview` attribute). |
| 22-25 | `DataStoreService:GetDataStore(Config.save.storeName)` inside a `pcall`. If it fails, `store` stays `nil` and the game runs on memory only. |
| 26 | `WalletLogic`, so a profile's money is normalised by one owner. |
| 28 | `pending`: writes the store refused, keyed by user id, with the snapshot and its expected revision. |
| 32-71 | `publish()` builds `ReplicatedStorage.BetaClient` before any player joins, with `SaveMode` = `datastore`, `test` or `unavailable`, a `SaveState` value (`starting`, `ready`, `retry`, `conflict`, `test`, `unavailable`), and a `ClientReady` handshake the client fires when it finds the folder. |
| 75-87 | `blank()`: the empty profile - `cores`, `wallet`, `shards`, `gems`, `pick`, `tutorialDone`, `firstRunDone`, `inventory`, `equipped`. |
| 89-94 | `copy()`: a deep copy, so a snapshot cannot change while the store is being called. |
| 96-117 | `hydrate()`: keeps every unknown field (cards, party, guide data, `deaths`), asserts that each known table field is a table or `nil`, sets `wallet.shards` from the old `shards`/`dust` field, normalises the wallet, and turns the `cores` map into a sorted list. This is why a new field can be added without a migration. |
| 119-152 | `Save.load(player)`: waits while a load is already running; refuses when `closing` or the player is gone; the key is `Config.save.keyPrefix .. player.UserId`; `GetAsync` runs with **`UseCache = false`**, so a rejoin on the same server reads the store, not the 4-second local cache; on success `s.profile` is set, `writable = true`, and **`s.expected = value.saveRevision`**; a Studio API error sets `preview` and warns "Progress is temporary"; any other error warns and leaves writes blocked. |
| 154-161 | `Save.profile = Save.load`, and `Save.isTest(player)`. |
| 164-180 | `Save.summary()`, one line per save: cores, shards, glimmer, lumen, pick, girls. |
| **183-202** | **`attempt()` - the write.** It copies the profile, puts a fresh `HttpService:GenerateGUID(false)` in `snapshot.saveRevision`, and calls `UpdateAsync`. Inside the callback: if the stored value is not a table, or **`previous.saveRevision ~= s.expected`**, it sets `conflict` and **returns `nil`, which cancels the write**. Otherwise it returns the snapshot with its user id for the metadata. On success it takes `result.saveRevision` as the new `s.expected`. |
| 205-212 | `remember()` keeps a refused write in `pending` with its expected revision and an attempt count. |
| 215-243 | `Save.save(player)`: returns `false` when there is no session, when it is **not `writable`** or when it is **still `loading`** - that is the load-before-write guard; it waits while `s.writing`, sets `writing`, calls `attempt`, clears it. A conflict makes the session **permanently unwritable** and names it `conflict`; any other refusal goes to `remember()` and the state `retry`. |
| 246-277 | The retry worker: every **5 s**, for each pending key, the same `saveRevision` guard in its own `UpdateAsync`. A conflict drops the retry (writing would lose the newer profile); any other error increments the count and warns every sixth attempt. |
| 280-288 | `Save.leave(player)`: sets `s.closing`, saves when the session is loaded and writable (twice at most), then clears the session. |
| 290-297 | `Save.flush()`: sets `closing = true`, spawns `Save.leave` for every session, waits for the table to empty, then prints any key still pending. |
| 300-315 | `Save.push()` writes the HUD attributes (`BETA_Cores`, `BETA_Shards`, `W_Shards`, `W_Glimmer`, `W_Lumen`, `BETA_Pick`); `Save.toast()` sets a toast attribute. |

**What calls it today.** `MiningService` (lines 53, 69, 106), `GirlCards` (153), `SeamRush` (227),
`TravelDoors` (549) and `Landing` (143) all call `Save.save` after an action, and many modules read
`Save.profile`. **No file calls `Save.leave`, and no file calls `Save.flush`.** A grep for `BindToClose`
over the whole beta project finds nothing, and `Save.leave` is never connected to `Players.PlayerRemoving`.
That is the hole: a player who earns something and leaves without triggering an action write keeps only
the previous save.

## 2. The two known ways a save loses data, and what stops each

### (a) Two servers write the same key

A player leaves server A and joins server B before A's write finishes, or a teleport opens the same key in
two places. Roblox says `SetAsync` **"can cause data inconsistency if two servers try to set the same key
at the same time"**, while `UpdateAsync` "reads the current key value from the server that last updated it
before making any changes" ([Data stores](https://create.roblox.com/docs/cloud-services/data-stores),
[best practices](https://create.roblox.com/docs/cloud-services/data-stores/best-practices)). Reading
first is not enough on its own: two reads can both see the same old value and both write.

* **Session locking stops it before the second write.** The first server writes a lock into the key's
  **metadata**, atomically, inside the same `UpdateAsync` call. Any other server that finds the lock does
  not proceed ([Player data and purchasing](https://create.roblox.com/docs/cloud-services/data-stores/player-data-purchasing);
  the community write-ups are [Session locking explained](https://devforum.roblox.com/t/session-locking-explained-datastore/846799)
  and [Datastore Session Locking](https://devforum.roblox.com/t/datastore-session-locking/740302)). The
  lock carries the server's job id and an expiry, so a server that dies does not block the key for ever.
* **Our revision guard stops the write itself.** `saveRevision` is a compare-and-swap: a second server
  loaded an older revision, so its `s.expected` is stale, the callback returns `nil`, the write is
  cancelled, and the session goes `conflict` instead of overwriting. `Save.luau` lines 183-202.
* **What is missing:** the lock. Today two servers can both load the same revision if neither has written
  yet, and the loser only finds out at its first write. Session locking closes that window; the revision
  guard only makes the loss visible and refuses it.

### (b) A save fires while the player is still loading

`Save.load` starts with a blank profile and fills it later. A save in that window writes the blank - or a
half-filled - profile over real data, and on the next join the player has lost everything.

* **Load-before-write stops it.** `Save.save` returns `false` while `s.loading` is true, and again while
  `s.writable` is false, and `writable` is set only after a successful read. `Save.load` also waits for an
  in-flight load to finish before it returns the profile. `Save.luau` lines 119-152 and 215-243. A second
  caller that arrives mid-load waits rather than reading a blank.
* **A session lock makes it stricter**, because the second server waits for the lock instead of loading a
  stale copy and then discovering the conflict.

## 3. The exact steps a rejoin test needs

**It needs a published place, and therefore Master's word.** Studio answers `StudioAccessToApisNotAllowed`
unless API access is enabled, and even then a Studio test is not the real path; the proof must be on a
published place with a real join and a real leave. Nothing here is published by us.

1. **Master says go,** and the place is published with this `Save.luau` in it. Record the version.
2. **One player, one device.** Join, and read `ReplicatedStorage.BetaClient.SaveMode`. It must be
   `datastore`; `unavailable` or `test` means the test cannot start.
3. **Earn a number that cannot be guessed.** Mine 3 nodes, or take a core and cut it. Write down the
   before number from `BETA_Shards` and `Save.summary` in the server output.
4. **Read the save line.** The output must show `[Save] wrote profile for <name> cores=… shards=…`. A
   `retry` or `conflict` state here is the test failing early, and the reason is in the warning.
5. **Leave fully** - back to the Roblox home screen, not a respawn - and wait **30 s** so the leave write
   has time to land.
6. **Join again.** `SaveMode` must be `datastore` again, and `BETA_Shards` must equal the number from step
   3. Compare `Save.summary`, not just the shards.
7. **The same test on a second server,** with the same account: join server A, earn, leave, join server B,
   and read. This is the case that needs the lock, and the one a single server can never show.
8. **The leave-with-no-action test:** join, earn nothing new, leave, join, and check the profile is intact
   and not blank. This is the test that fails today, because nothing calls `Save.leave`.
9. **Record all of it** in `docs/SAVE-ACKS.md` style: version, what was earned, both readings, the log
   lines, and the verdict.

## 4. What could still fail

* **`StudioAccessToApisNotAllowed`.** In Studio, DataStore calls fail unless API access is enabled for the
  experience, and our own log records exactly this: `projects/hidden-gems-beta/RESUME.md` line 238 says
  "`DataStoreService` answers `StudioAccessToApisNotAllowed` in this..." and line 275 says rejoin
  persistence is unproven. The code handles it (`preview` mode, "Progress is temporary"), which is why the
  bug hides: Play works, and nothing is saved. See
  [Data stores](https://create.roblox.com/docs/cloud-services/data-stores).
* **The 6-second throttle.** The old rule - one write per key per 6 s - **was removed on 2023-06-23**
  ([announcement](https://devforum.roblox.com/t/removal-of-6s-cool-down-for-data-stores/2436230)); it is
  still described in older references such as
  [Details on DataStoreService for Advanced Developers](https://devforum.roblox.com/t/details-on-datastoreservice-for-advanced-developers/175804)
  (6 s write cooldown, 5 s cache). What still throttles is the **per-key throughput limit** over a rolling
  60 s, and the per-server limit of **60 + 10 per player** requests a minute, which the same announcement
  repeats. Throttling shows up as `DatastoreThrottled` or `KeyThrottled`, and a full queue drops the
  request outright (`GetAsyncThrottle` 301, `SetAsyncThrottle` 302, `IncreAsyncThrottle` 303, and the
  ordered variants 305-306): [error codes and limits](https://create.roblox.com/docs/cloud-services/data-stores/error-codes-and-limits).
  A dropped request is not a lost write here, because `attempt` catches the error and `remember()` keeps
  the snapshot - but a drop during shutdown has only the retry worker's 5 s and the close window.
* **A save that never fires because the player left mid-write.** This is today's real fault. `Save.leave`
  is never connected to `Players.PlayerRemoving`, and `Save.flush` is never connected to `BindToClose`, so
  a leave does not save and a shutdown does not flush. Inside the module a leave is careful - it waits
  while `s.writing`, saves twice at most, and `flush` waits for the session table to empty - but nobody
  calls it. `UpdateAsync`'s callback also may not yield
  ([Data stores](https://create.roblox.com/docs/cloud-services/data-stores)); ours does not, so that part
  is safe.
* **The cache.** `GetAsync` caches a key for about 4 seconds, so a plain verification read can return
  stale data; `UseCache = false` is the documented way to read past it
  ([versioning, listing and caching](https://create.roblox.com/docs/cloud-services/data-stores/versioning-listing-and-caching),
  [GlobalDataStore](https://create.roblox.com/docs/reference/engine/classes/GlobalDataStore)). Our load
  already sets it; the test's own read must not.
* **Reading the profile too early.** A client that reads `BETA_Shards` before `Save.load` returns sees 0.
  The `SaveState` value and the `ClientReady` handshake exist for this; the test waits for `ready`.

## How a well-known open-source project does it

**ProfileStore** (Mad Studio, **Apache-2.0**, successor to ProfileService) is the reference most Roblox
projects copy: [github.com/MadStudioRoblox/ProfileStore](https://github.com/MadStudioRoblox/ProfileStore),
[docs](https://madstudioroblox.github.io/ProfileStore), [DevForum thread](https://devforum.roblox.com/t/profilestore-save-your-player-data-easy-datastore-module/3190543).
It is one `ModuleScript` that caches a profile on one server, takes a **session lock** so no other server
may use the key too soon, handles lock conflicts, and auto-saves on a timer plus once at
`Profile:EndSession()`. It also exposes `ProfileStore.DataStoreState`, which starts at `NotReady` and moves
to `NoInternet`, `NoAccess` or `Access`
([API docs](https://github.com/madstudioroblox/profilestore/blob/main/docs/api.md)) - the same three
outcomes our `SaveMode` publishes as `unavailable`, `test` and `datastore`. Its predecessor,
[ProfileService](https://github.com/MadStudioRoblox/ProfileService), is also Apache-2.0 and is marked
"no longer supported" in favour of ProfileStore.

**What we take from it, and what we do not.** The revision guard and the load-before-write rule are already
ours, in fewer lines. The part worth copying is the lock, and the part worth copying first is cheaper: a
save on leave and a flush on shutdown.

## Next

**Connect the two calls we already wrote.** In the server boot, add
`Players.PlayerRemoving:Connect(Save.leave)` and `game:BindToClose(function() Save.flush() end)`. It is
about four lines, it needs no DataStore access to write, and it is the difference between a rejoin test
that proves persistence and one that proves the last action happened to save. Until it lands, step 8 of
the test fails by design. The build chat owns `src`; this page is the brief.

After that, and only with Master's word: the session lock, taken as ProfileStore takes it - a lock value in
the key's metadata, written inside the same `UpdateAsync`, with an expiry, and a wait for the previous owner
to finish.

## Sources

- Roblox, [Data stores](https://create.roblox.com/docs/cloud-services/data-stores) - `SetAsync` vs
  `UpdateAsync`, the no-yield rule for the callback.
- Roblox, [Best practices for data stores](https://create.roblox.com/docs/cloud-services/data-stores/best-practices)
  - prefer `UpdateAsync` when two servers may write the same key.
- Roblox, [Implement player data and purchasing systems](https://create.roblox.com/docs/cloud-services/data-stores/player-data-purchasing)
  - the session lock written atomically in the key's metadata.
- Roblox, [Data store error codes and limits](https://create.roblox.com/docs/cloud-services/data-stores/error-codes-and-limits)
  - `KeyThrottled`, `DatastoreThrottled`, and the dropped-request codes.
- Roblox, [Data store versioning, listing, and caching](https://create.roblox.com/docs/cloud-services/data-stores/versioning-listing-and-caching),
  and [GlobalDataStore](https://create.roblox.com/docs/reference/engine/classes/GlobalDataStore) - the
  4-second cache and `UseCache = false`.
- Roblox DevForum, [Removal of 6s Cool Down for Data Stores](https://devforum.roblox.com/t/removal-of-6s-cool-down-for-data-stores/2436230)
  - the 6 s rule is gone since 2023-06-23; the per-server limit is 60 + 10 per player.
- Roblox DevForum, [Details on DataStoreService for Advanced Developers](https://devforum.roblox.com/t/details-on-datastoreservice-for-advanced-developers/175804)
  - the older 6 s write cooldown and cache notes.
- Roblox DevForum, [Session locking explained (Datastore)](https://devforum.roblox.com/t/session-locking-explained-datastore/846799)
  and [Datastore Session Locking](https://devforum.roblox.com/t/datastore-session-locking/740302) - the
  pattern and its sample code.
- [ProfileStore](https://github.com/MadStudioRoblox/ProfileStore) (Apache-2.0),
  [docs](https://madstudioroblox.github.io/ProfileStore),
  [API reference](https://github.com/madstudioroblox/profilestore/blob/main/docs/api.md),
  [DevForum thread](https://devforum.roblox.com/t/profilestore-save-your-player-data-easy-datastore-module/3190543)
  - the open-source reference for session locking and auto-save.
- [ProfileService](https://github.com/MadStudioRoblox/ProfileService) (Apache-2.0) - the earlier version,
  superseded by ProfileStore.
- Our own record: `projects/hidden-gems-beta/RESUME.md` lines 238 and 275 (the Studio API failure and the
  unproven rejoin), and `server/Save.luau` at the lines above.
