# How Roblox games link places (travel between maps)

Written from Roblox's own documentation, page by page. Every claim carries its page. Where the docs are silent,
this file says so instead of filling the gap. Sources are listed at the end.

The doc pages were read on 2026-12-12. Roblox changes these pages; the `TeleportService` family moved several
old functions to deprecated, so check the page before writing new code.

## 1. One universe, many places

- A **game** is "a collection of places that players join through the game's start place. Data stores, secrets,
  analytics, and in-game purchases are all scoped to the game", and Roblox also calls it an **experience** or a
  **universe** — https://create.roblox.com/docs/onboarding/developers
- A **place** is "a scene or zone within a game, with its own data model. Each server runs one place, and moving
  players between places requires a teleport." — same page.
- Places are "comparable to scenes in Unity or maps in Unreal Engine" and a game "can have one or multiple
  places" — https://create.roblox.com/docs/production/publishing/publish-games-and-places
- A published game gets "a unique `UniverseID`" — same page.
- `DataStoreService` "gives access to persistent data storage **across places in a game**" —
  https://create.roblox.com/docs/reference/engine/classes/DataStoreService . Expressed as a rule: "Data stores
  are consistent per game, so any place in a game can access and change the same data, including places on
  different servers." — https://create.roblox.com/docs/cloud-services/data-stores
- `MemoryStoreService` is "fast in-memory data storage accessible from all servers in a live session", with
  quotas "applied on the game level" and a "universe-level request unit limit" —
  https://create.roblox.com/docs/cloud-services/memory-stores
- `MessagingService` "allows servers of the same experience to communicate with each other" —
  https://create.roblox.com/docs/reference/engine/classes/MessagingService
- `Player:GetJoinData()` is server-only and returns `TeleportData`, `SourceGameId`, `SourcePlaceId`, `Members`,
  `LaunchData` and `GameJoinContext` ("If a server initiates the player's teleport, the dictionary that this
  method returns includes the player's teleport data") —
  https://create.roblox.com/docs/reference/engine/classes/Player/GetJoinData
- Roblox's own example of splitting a game: "if you want players to join a dungeon before teleporting to either
  a vast desert or spooky island, you can organize the assets for each area into their own place" —
  https://create.roblox.com/docs/production/publishing/publish-games-and-places

**Cross-universe.** A group teleport is refused: "Groups of players can only be teleported within a single
experience." — https://create.roblox.com/docs/reference/engine/classes/TeleportService/TeleportAsync . A
teleport to another experience you do not own "fails by default" —
https://create.roblox.com/docs/reference/engine/classes/TeleportService . Inbound, the creator dashboard
setting `Access Control for Places` offers "Fully open", "Limited to same universe" and "Secure within universe
only" — https://create.roblox.com/docs/projects/teleport . Cross-experience teleport needs "Allow Third Party
Teleports", and that setting is billed as control over teleports "to games that you don't own" — same page.

## 2. `TeleportService:TeleportAsync` in full

Signature, exact: `TeleportAsync(placeId: int64, players: Instances, teleportOptions?: Instance): Instance` —
https://create.roblox.com/docs/reference/engine/classes/TeleportService

- `placeId` — "The place ID the player(s) should be teleported to."
- `players` — "An array of the player(s) to teleport." Max 50 in one call: "No more than 50 players can be
  teleported with a single `TeleportAsync()` call." —
  https://create.roblox.com/docs/reference/engine/classes/TeleportService/TeleportAsync
- `teleportOptions` — optional. "If this is not passed, no result will be returned." With it, the call returns a
  `TeleportAsyncResult` with information about the final destination.
- Server only: "you can only call `TeleportAsync()` from server scripts." —
  https://create.roblox.com/docs/projects/teleport
- With no server routing field, "users are teleported into a public server; the information of the first user in
  the list is used for matchmaking." — same page.
- There is no `loadMode` parameter. The current documented signature has three arguments and nothing else.

`TeleportOptions` properties, per https://create.roblox.com/docs/reference/engine/classes/TeleportOptions :

| Property | Meaning in the docs |
|---|---|
| `ServerInstanceId` | "indicates the `DataModel.JobId` of the server instance the user(s) should be teleported to." Use for "a known server". |
| `ReservedServerId` | "developer-supplied identifier for a reserved server. Set it to any random GUID… The first teleport using some new ID creates the reserved server. Reusing the same ID routes subsequent teleports to that same reserved server." |
| `VipServerId` | VIP (private) server, "Set it to the `DataModel.PrivateServerId` of the target VIP server." A VIP id is "scoped to the experience that owns the VIP server… using it with a place ID from a different experience is rejected." |
| `ForcePublicServer` | `boolean`, default `false`. Stops the engine inferring a return to a VIP server for a single-player teleport. |
| `ReservedServerAccessCode` | **Deprecated**: "deprecated and no longer supported". |
| `ShouldReserveServer` | **Deprecated**: "When set to true, a reserved server is created and the player(s) are teleported to the new server." |

More rules from the same page:

- "Only one of the following private server routing fields may be set at a time. Setting more than one causes an
  error: `ReservedServerId`, `VipServerId`, `ReservedServerAccessCode`, `ShouldReserveServer`,
  `ServerInstanceId`."
- Data goes through `TeleportOptions:SetTeleportData(teleportData)` and `GetTeleportData()`.
- A reserved id must be made on the server: "Always call `HttpService:GenerateGUID(false)` from a server Script to
  prevent clients from predicting or controlling reserved server IDs", and it must be persisted if players must
  rejoin that server — https://create.roblox.com/docs/projects/teleport-private-servers

Documented failure modes of the call itself: invalid place id ("below 0"), empty player list, a list holding a
non-Player, wrong type for options, "TeleportAsync called from Client", and "Incompatible Parameters" for
conflicting routing fields — https://create.roblox.com/docs/reference/engine/classes/TeleportService

**What happens to the player's data:** "Teleporting a user between places discards any local data associated with
that user." — https://create.roblox.com/docs/projects/teleport . This is the sentence that decides the data
design: nothing in the character, the backpack or a module's memory follows the player.

### The other teleport functions, and their status

- `TeleportAsync` "serves as the all-encompassing method to teleport a player or group of players from one server
  to another" — https://create.roblox.com/docs/reference/engine/classes/TeleportService
- `Teleport` — "should not be used for new work; the numerous teleport functions have been combined into…
  `TeleportAsync()`".
- `TeleportToPlaceInstance` — page header says "Use `TeleportAsync()` instead." It took `placeId`, `instanceId`
  ("the `DataModel.JobId` of the server instance to teleport to"), optional player, `spawnName`, `teleportData`
  and a loading screen.
- `TeleportToPrivateServer` — "deprecated and no longer supported… Use `TeleportAsync()` with
  `TeleportOptions.ReservedServerId` instead."
- `TeleportPartyAsync`, `TeleportToSpawnByName`, `ReserveServer` / `ReserveServerAsync` — all deprecated in favour
  of `TeleportAsync`; the reserve function is replaced by "Generate a GUID with `HttpService:GenerateGUID()` and
  pass it as `TeleportOptions.ReservedServerId`."
- `GetPlayerPlaceInstanceAsync(userId)` — server only, returns `(currentInstance, error, placeId, instanceId)`,
  and "does not work during playtesting in Roblox Studio." Use it for the "join a friend" pattern, then pass the
  id through `ServerInstanceId`.

## 3. The three patterns games actually use

1. **Public server, place only** — `TeleportAsync(placeId, {player})`. The simplest link, and what the two map
   gates in this repo already do. A public server of the destination is chosen for the player; a new one starts
   if none has space. This is what "travel to another map" means in nearly every Roblox game.
2. **A hub or lobby place** — a place whose job is to gather players and then send them on. Roblox describes it as
   ordinary multi-place design, not a feature: "Many games are subdivided into multiple places, such as a fantasy
   world with towns, castles, dungeons, and a vast forest." —
   https://create.roblox.com/docs/projects/teleport . The reserved-server docs describe lobby flows directly
   ("Use lobby servers to run matchmaking periodically" — https://create.roblox.com/docs/cloud-services/memory-stores ).
   There is no "lobby" setting; a lobby is a place that calls `TeleportAsync`.
3. **A known server** — `TeleportOptions.ServerInstanceId = jobId` (the modern form of
   `TeleportToPlaceInstance`). Needed when the party must land on the same server, e.g. "join my friend" or a
   reserved arena server. The `JobId` "is unique per running instance and changes when the server restarts", and
   `PrivateServerId` matches your `ReservedServerId` — https://create.roblox.com/docs/projects/teleport-private-servers

**Start place.** "When you create a new game, it opens a start place that all players will load into when they
join the game. The start place represents the overall game until you add additional places." —
https://create.roblox.com/docs/production/publishing/publish-games-and-places . It is marked with a star in the
dashboard — https://create.roblox.com/docs/projects/configure-games . Changing it is not instant: the documented
route is Creator Dashboard → Configurations → Places → Edit in Studio on the new candidate → File → Publish As →
same game tile → choose the current start place → **Overwrite** ("Do not select Publish") —
https://create.roblox.com/docs/production/publishing/publish-games-and-places . The start place also gates
access: `Access Control for Places` "Controls whether players can join any place in your game or must first join
the start place", with a per-place `Direct Access Control` override —
https://create.roblox.com/docs/projects/teleport

## 4. Player data across a teleport

The hard rule first: **local data is discarded** ("Teleporting a user between places discards any local data
associated with that user" — https://create.roblox.com/docs/projects/teleport ). The docs then prescribe the fix:
"If your game utilizes secure user data like in-game currency or inventory, implement data stores or memory
stores to maintain data from place to place." Only "basic non-secure data" belongs in teleport data.

So a correct jump looks like this:

1. **Save before the call.** Write the player's key with `UpdateAsync`/`SetAsync` and wait for it to finish, then
   call `TeleportAsync`. The docs state the general rule — "Save it periodically, when the player leaves, when
   the server shuts down, and at critical checkpoints such as purchase processing." —
   https://create.roblox.com/docs/cloud-services/data-stores/best-practices — and that local data is dropped at
   the teleport. The docs do not print a single sentence "call save then teleport"; it follows from those two.
2. **Keep the normal save paths too.** `Players.PlayerRemoving` "fires right before a Player leaves the
   experience… useful for storing player data using a GlobalDataStore" —
   https://create.roblox.com/docs/reference/engine/classes/Players . `DataModel:BindToClose` "binds a function to
   be called before the server shuts down" and its bound functions "run at the same time" —
   https://create.roblox.com/docs/reference/engine/classes/DataModel/BindToClose . Do not save only on leave:
   "If you only save the player's data when they leave the game with `onPlayerRemoving`, you might lose their
   latest progress if they unexpectedly disconnect", and autosave every "30 to 120 seconds" —
   https://create.roblox.com/docs/tutorials/use-case-tutorials/data-storage/save-player-data
3. **Session locking is the documented defence** against the source and destination servers touching the same key
   at once. The docs name teleporting as the exact race: "these scenarios… occur, particularly in situations where
   a player disconnects from one server and connects to another in rapid succession (for example, while
   teleporting)", and the lock is taken "atomically… inside the same `UpdateAsync()` call" —
   https://create.roblox.com/docs/cloud-services/data-stores/player-data-purchasing
4. **If the write fails,** the player still teleports but arrives to whatever the destination reads, which is the
   older copy: the work done between the last save and the jump is gone. This is the documented mechanism (local
   data dropped, data store read on arrival) plus the plain meaning of a failed `SetAsync`/`UpdateAsync`; the docs
   do not spell out the loss list themselves.

**Atomic jump, in practice:** save (and confirm) → mark the session as "in transit" in the same record → call
`TeleportAsync` and only clear the reason for travel when the save returned ok → on the destination, read the
record once, before the first gameplay write, and clear the in-transit flag. If the save fails, refuse the jump and
tell the player. That keeps state either wholly old or wholly new.

## 5. What the player sees, and what happens when the jump fails

- Default: "When a user triggers a teleport, they see the standard Roblox loading screen as they wait for the new
  place to load." — https://create.roblox.com/docs/projects/teleport
- Custom screen: `TeleportService:SetTeleportGui(gui)` on the client. "Any scripts within the ScreenGui do not
  run." During the teleport the screen is parented to `CoreGui`; once the destination has loaded it is "parented to
  nil", and `GetArrivingTeleportGui()` fetches it there —
  https://create.roblox.com/docs/reference/engine/classes/TeleportService
- **`TeleportInitFailed`** — `(player, teleportResult, errorMessage, placeId, teleportOptions)`. It "fires on both
  the client and the server when a request to teleport from a function such as `TeleportAsync()` fails and the
  player does not leave the current server. It provides a reason for the failure, as well as all of the information
  necessary to retry the teleport. If a group teleport fails, the event will fire once per player." The options
  argument "is not identical to the one passed to the original `TeleportAsync()` call" but is enough to retry to
  the same destination — https://create.roblox.com/docs/reference/engine/classes/TeleportService
- **The player stays where they were on failure** — the words above, "does not leave the current server".
- A call can also succeed and then fail "at the last moment without throwing an error and leave the user in the
  server. When this happens, it triggers `TeleportInitFailed`." — https://create.roblox.com/docs/projects/teleport
- The documented retry recipe uses `ATTEMPT_LIMIT = 5`, `RETRY_DELAY = 1`, `FLOOD_DELAY = 15`; on
  `Flooded` wait the flood delay, on `Failure` the retry delay, and "if the teleport is invalid, report the error
  instead of retrying" — same page.
- `TeleportResult` values: `Success`, `Failure` ("failed for an unknown reason"), `GameNotFound`, `GameEnded`,
  `GameFull`, `Unauthorized`, `Flooded` ("Too many teleport requests have been made recently"), `IsTeleporting` —
  https://create.roblox.com/docs/reference/engine/enums/TeleportResult
- Client-side data reading is unsafe: "Exploiters can spoof teleport data. Send secure data such as player
  currency through a server-side service such as DataStoreService to prevent tampering." —
  https://create.roblox.com/docs/reference/engine/classes/TeleportService . Server-side `GetJoinData` is the safe
  read, though the docs still say the values "can still potentially be abused by an exploiter" —
  https://create.roblox.com/docs/reference/engine/classes/Player/GetJoinData

## 6. What makes it feel seamless

- **The destination must exist.** A teleport needs a real place id in the same experience; `GameNotFound`,
  `GameEnded` and `GameFull` are the failure results when it does not work out
  (https://create.roblox.com/docs/reference/engine/enums/TeleportResult ). A public destination always has the
  option of a fresh server; a reserved-server destination must have been created first by a teleport carrying its
  `ReservedServerId`.
- **Preload.** Nothing in the docs ties `ContentProvider:PreloadAsync` to teleport itself; the loading screen is
  Roblox's, not the game's (https://create.roblox.com/docs/projects/teleport ). The game-side equivalent is to
  build the travel prompt on a `ProximityPrompt` or a GUI button, so the request comes after the player already has
  the destination's name on screen.
- **A short fade and a "travel" prompt** are game UI, not engine features: `SetTeleportGui` is the documented hook
  for a custom loading screen, and the docs warn that scripts inside it do not run
  (https://create.roblox.com/docs/reference/engine/classes/TeleportService ). A fade must therefore be finished
  before the call, or drawn by the custom screen.
- **Name the destination and the way back.** The pattern the docs support is symmetric: the destination place
  reads `Player:GetJoinData()` to learn where the player came from (`SourcePlaceId`) and can offer a return gate
  (https://create.roblox.com/docs/reference/engine/classes/Player/GetJoinData ).
- **Wait for the server.** Sending a player to a public server means a new server may start for them; the docs
  note matchmaking uses "the first user in the list" (https://create.roblox.com/docs/projects/teleport ), so a
  party should travel in one call, not one call per player.

## 7. Limits and gotchas

- **One experience only.** Group teleports: "Groups of players can only be teleported within a single
  experience." (https://create.roblox.com/docs/reference/engine/classes/TeleportService/TeleportAsync ). Studio
  testing: "You can only teleport between places that share the starting place's `GameId`." —
  https://create.roblox.com/docs/projects/teleport . Two places in two different universes cannot link, full stop.
  This matters here: BETA, W02 and W03 currently sit in three different universes.
- **50 players per call**, above (same `TeleportAsync` page).
- **Rate limiting** exists as `Enum.TeleportResult.Flooded` = "Too many teleport requests have been made
  recently." (https://create.roblox.com/docs/reference/engine/enums/TeleportResult ). No numeric rate limit is
  published; the documented defence is a per-player cooldown plus the flood delay in the retry loop
  (https://create.roblox.com/docs/projects/teleport ). The map gates in this repo already use a 3 second cooldown.
- **Teleport data is small and public.** Docs say "basic non-secure data" only
  (https://create.roblox.com/docs/projects/teleport ), and "visible to the client and unencrypted". Allowed types
  are primitives, value types (Vector3, CFrame, Color3 and similar), and "tables and arrays (without mixed keys)…
  nested up to a reasonable depth and size"; Instances, functions, signals and `SharedTable` are "removed before
  the teleport completes" with a console error — https://create.roblox.com/docs/reference/engine/classes/TeleportOptions .
  **No byte limit is documented.** Do not quote a number; keep teleport data to an id and a name.
- **What does not work in Studio.** Studio can now run `TeleportAsync` in Test and Team Test "without publishing
  your experience. When a teleport runs during a test, the destination place opens as a new test server." Only
  `TeleportAsync` is supported there; `Teleport()`, `TeleportPartyAsync()` and `TeleportToPlaceAsync()` are not.
  In Test mode `PrivateServerId` and `JobId` are "always empty"; in Team Test every server is private; "VIP
  teleports… fail in testing"; `GetPlayerPlaceInstanceAsync()` "doesn't work in testing" —
  https://create.roblox.com/docs/projects/teleport . Data stores are off by default in Studio and isolated from
  one another — https://create.roblox.com/docs/cloud-services/data-stores — and "The data in `MemoryStoreService`
  is isolated between Studio and production" — https://create.roblox.com/docs/cloud-services/memory-stores
- **Must be tested in a published place:** VIP (`VipServerId`) teleports, `GetPlayerPlaceInstanceAsync`, the
  `PromptExperienceDetailsAsync` join button ("always be disabled during Studio playtesting"), real
  `JobId`/`PrivateServerId` values, and true cross-place data handoff through DataStore.
- **Client-initiated teleports are a real hole.** "Once inside a universe, clients can teleport to any place
  within that universe… Disabling 'Direct Access' only removes the Join button… it does not prevent
  client-initiated teleports." Mitigation: set Access Control for Places to "Secure within universe only", which
  blocks "client-initiated teleports at the platform level before the player ever joins" —
  https://create.roblox.com/docs/scripting/security/access-control
- **Cross-play caveat:** on consoles with cross-play off, "players arrive in a different server", detectable with
  `DataModel.MatchmakingType` — https://create.roblox.com/docs/reference/engine/classes/TeleportService

## Sources

- Universe and place: https://create.roblox.com/docs/onboarding/developers ,
  https://create.roblox.com/docs/production/publishing/publish-games-and-places ,
  https://create.roblox.com/docs/projects/configure-games
- Teleporting, in full: https://create.roblox.com/docs/projects/teleport ,
  https://create.roblox.com/docs/reference/engine/classes/TeleportService ,
  https://create.roblox.com/docs/reference/engine/classes/TeleportService/TeleportAsync ,
  https://create.roblox.com/docs/reference/engine/classes/TeleportOptions ,
  https://create.roblox.com/docs/reference/engine/enums/TeleportResult ,
  https://create.roblox.com/docs/projects/teleport-private-servers
- Data: https://create.roblox.com/docs/cloud-services/data-stores ,
  https://create.roblox.com/docs/cloud-services/data-stores/best-practices ,
  https://create.roblox.com/docs/cloud-services/data-stores/player-data-purchasing ,
  https://create.roblox.com/docs/cloud-services/memory-stores ,
  https://create.roblox.com/docs/tutorials/use-case-tutorials/data-storage/save-player-data ,
  https://create.roblox.com/docs/reference/engine/classes/DataStoreService ,
  https://create.roblox.com/docs/reference/engine/classes/DataModel/BindToClose ,
  https://create.roblox.com/docs/reference/engine/classes/Players ,
  https://create.roblox.com/docs/reference/engine/classes/Player/GetJoinData
- Security and access: https://create.roblox.com/docs/scripting/security/access-control ,
  https://create.roblox.com/docs/reference/engine/classes/MessagingService

## What the docs do not say (do not invent these)

1. No numeric size limit for teleport data; only "a reasonable depth and size".
2. No numeric teleport rate limit; only the `Flooded` result.
3. No `loadMode` argument on `TeleportAsync`.
4. No sentence stating that `PlayerRemoving` fires on a teleport specifically; it fires "right before a Player
   leaves the experience".
5. No single documented recipe "save, then teleport"; it follows from "local data is discarded" plus the DataStore
   guidance.
6. No documented 30 second `BindToClose` budget — the page describes the hook, not a timeout.
