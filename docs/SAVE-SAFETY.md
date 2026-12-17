# SAVE SAFETY

Standing rule: **just make you dont loose eveythign we have been working on.**

The risk is real: Boofy saved the v650 HUD repair in the place (restored the old `HudLayout`
140-key API used by HUD, `FieldBag` and `HudNotices`, and the `Shop`/`Outfitters` buy path), while
this repo still holds the 12 and 13 December copies of `HudLayout.luau` and `Shop.luau` and does not
hold `HudNotices` or `Outfitters` at all (it did not hold `FieldBag` then either; `FieldBag` was
synced later in `b8d5b427`, see section 3). A whole-`src` save would write our old copies
back over his work.

## 1. Before every save: back up the whole place, keep five

1. Take a full copy of **every script in the place**, not just the repo's tracked `src` files (132
   in the build count; 126 in `src` here), plus the part snapshot. Put both in one folder named by place version and UTC time:
   `captures/save-safety/BETA-v<next>-<YYYYMMDD-HHMMZ>/`.
2. In Studio (Edit, before saving), save/export the open place as XML to
   `captures/save-safety/BETA-v<next>-<YYYYMMDD-HHMMZ>/place.rbxlx`, then extract every script in it:
   ```
   python3 scripts/place_scripts.py extract --place captures/save-safety/BETA-v<next>-<YYYYMMDD-HHMMZ>/place.rbxlx --out captures/save-safety/BETA-v<next>-<YYYYMMDD-HHMMZ>/scripts
   ```
   `extract` copies every `Script`, `LocalScript` and `ModuleScript` in the place, including
   place-only scripts, and writes `manifest.json` with a hash for each.
3. Take the part snapshot from the same Edit state:
   ```
   python3 tools/p142_parts_export.py captures/save-safety/BETA-v<next>-<YYYYMMDD-HHMMZ>/parts.json
   python3 scripts/place_snapshot.py take before --parts captures/save-safety/BETA-v<next>-<YYYYMMDD-HHMMZ>/parts.json --dir captures/save-safety/BETA-v<next>-<YYYYMMDD-HHMMZ>
   ```
4. Keep the **last five** backup folders under `captures/save-safety/`; once the new one is complete,
   delete older folders beyond the five newest. The folder must contain `place.rbxlx`, `scripts/`
   and `parts.json` (plus `before.json`).
5. Where they live: `captures/save-safety/BETA-v<version>-<time>/` on this machine. They are
   **gitignored** because `.gitignore` ignores `captures/`: large place exports and script copies
   stay local and must never be committed or force-added.

## 2. Never write a script the build chat did not change this pass

A save writes **only the files the build chat changed this pass, by exact name**. Nothing else.
List them explicitly, one repo path or exact basename per line, and pass that list to the push tool:

```
python3 tools/deploy.py push projects/hidden-gems-beta/src/shared/PickaxeClip.luau
```

`tools/deploy.py push` and `tools/beta_push.py` now refuse an empty changed list and refuse unknown
names or substrings; each selected name maps to exactly one repo file. Never run a whole-`src` push
and never "sync everything" to make a hash check pass. This is what stops one side's save from
rolling back the other side's work. `scripts/src_sync.py apply` already writes only the files named
in its patch; keep it that way.

## 3. Boofy's scripts are read-only and must never be written from `src`

These place-only scripts exist in the place and not in this repo. They are **Boofy's and read-only
for us**: never write them from `src`, never create a repo file with one of these names, and never
push a repo file onto their place path.

| place-only script | owner | read-only rule |
| --- | --- | --- |
| `HudNotices` | Boofy | read-only for us; never write from `src` |
| `Outfitters` | Boofy | read-only for us; never write from `src` |
| `Boot` | Boofy | read-only for us; never write from `src` |

`FieldBag` left this table in `b8d5b427` (Round 12 source sync): the build chat synced the live
v781 copy into `src/starter/FieldBag.luau` and mapped it in `default.project.json` as
`StarterPlayer.StarterPlayerScripts.FieldBag`. It is now a synced read-only script, not a
place-only shadow.

`FootDust` is not in this table: Boofy's 20:32 and 21:34 UTC notes in `SAVE-LOCK.md` say `FootDust` is
ours alone and read-only for him. `src/client/FootDust.luau` is our script; it is not a Boofy
place-only shadow.

The full list is whatever
`python3 scripts/place_scripts.py diff --place <place-export.rbxlx> --src projects/hidden-gems-beta/src`
prints as `place only`. Add every new place-only name to this table.

**Read-only scripts (synced):** `HudLayout`, `Shop` and `FieldBag` are also **Boofy's and read-only for us**.
The repo now holds their restored v650 versions so the next repo save writes them back unchanged,
not so we may rewrite them. Never write these from `src` or push an old copy onto them (see
`plans/RESTORE-V650.md`).

| read-only script | owner | read-only rule |
| --- | --- | --- |
| `HudLayout` | Boofy | read-only for us; never write from `src`; synced v650 copy in `src/shared/HudLayout.luau` |
| `Shop` | Boofy | read-only for us; never write from `src`; synced v650 copy in `src/server/Shop.luau` |
| `FieldBag` | Boofy | read-only for us; never write from `src`; synced v781 copy in `src/starter/FieldBag.luau` (`b8d5b427`) |

## 4. The guard test

`scripts/test/test_save_safety.py` checks, with no Studio needed:

1. `tools/deploy.py` and `tools/beta_push.py` refuse an empty changed list with exit 2 and call the
   place writer zero times.
2. `deploy.select_changed` accepts only exact repo paths or exact filenames under `src`; it rejects
   empty names, unknown names, substrings and ambiguous names.
3. `deploy.push` and `beta_push.main` write exactly the named files and never another repo file; a
   two-name changed list writes exactly those two place paths and nothing else.
4. Every `.luau` file under `projects/hidden-gems-beta/src` is checked against the place-only table
   above: if `src` ever gains a file whose name would shadow a place-only script, the test fails
   naming that file. `HudLayout`, `Shop` and `FieldBag` are listed as synced read-only scripts and
   stay read-only.
5. The doc still names the backup folder, the last-five rule, the gitignored `captures/` location,
   all known place-only and read-only scripts, and the seven rules.

## 5. Restore recipe

**One script from the place's version history (Studio):**

1. The repair must run in Studio, not from this desk; pause all pushes first.
2. Open `Window > Version History` in a **second Studio session**, never the live BETA session. Find the last good version (for example v650), click `⋮` beside it and choose **Open Local Copy**. This opens that version in a new Studio session without touching the live place. Never press **Restore**.
3. In the old copy, select the script in Explorer (for example `ReplicatedStorage.Shared.HudLayout`
   or `ServerScriptService.BetaServer.Shop`), open it, select all its `Source` and copy it.
   (If `View Script History` is available on the script in the live place, you can copy the older
   commit from there instead.)
4. Return to the live place in Edit mode. Open the **same script at the same path** and paste the
   copied `Source` over it, or recreate the script with the same class/name/parent if it was deleted.
   Save only that change in Studio. Never restore a whole place just to get one script back, because
   that rolls back every other newer edit.
5. For a deleted place-only script, copy the script from the old Studio session into the same parent
   in the live place with the same class and name; never create it in `src`.

**A whole save from the step 1 copies:**

1. Find the newest good backup, for example
   `captures/save-safety/BETA-v<version>-<YYYYMMDD-HHMMZ>/` (it holds `place.rbxlx`, `scripts/` and
   `parts.json`).
2. Open `place.rbxlx` in a **new** Studio session with `File > Open from File`. Check the script
   count in `scripts/manifest.json` and the part count in `before.json`/`parts.json` before doing
   anything.
3. To restore the whole place: choose `File > Save to Roblox As`, select the same game and place,
   and confirm. Studio creates a new saved version from the backup; it does not publish. To restore
   only some scripts, copy those script files from `scripts/` into the live place by exact path
   instead, and leave the other place scripts alone.
4. Compare against the backup with `place_scripts.py diff` and `place_snapshot.py diff`; prove in
   Play, then publish when the build chat decides the restore is good. Restoring a version never
   deletes the newer versions from version history.

## 6. The one repair owed now: Boofy's v650 HUD

The build chat owns this repair. Do not push old repo copies of `HudLayout.luau` or `Shop.luau`.
Exact build-chat steps:

1. **Pause pushes.** Do not run `tools/deploy.py push`, `tools/beta_push.py`, `tools/p142.py` or any
   other push until Play proof below passes. Tell the desk to stop saving.
2. **Back up the current place, and open v650 beside it.** Follow rule 1 for the current place. Then, in a **second Studio session**, never the live BETA session, use `Window > Version History` → `⋮` on **v650** → **Open Local Copy** → `File > Save to File As` to
   `captures/save-safety/BETA-v650/place.rbxlx`. Extract and compare:
   ```
   python3 scripts/place_scripts.py extract --place captures/save-safety/BETA-v650/place.rbxlx --out captures/save-safety/BETA-v650/scripts
   python3 scripts/place_scripts.py diff --place captures/save-safety/BETA-v650/place.rbxlx --src projects/hidden-gems-beta/src
   diff -ru captures/save-safety/BETA-v<current>-<YYYYMMDD-HHMMZ>/scripts captures/save-safety/BETA-v650/scripts
   ```
   In the v650 Explorer, locate `ReplicatedStorage.Shared.HudLayout`,
   `ServerScriptService.BetaServer.Shop`, `HudNotices`, `FieldBag` and `Outfitters` (use Explorer
   search or find the scripts under `BetaServer`/`Shared`/`BetaClient`); record the exact paths and
   the full `Source` of each. Confirm v650 `HudLayout` is the 140-key API used by HUD, `FieldBag`
   and `HudNotices`, and that v650 holds the `Shop`/`Outfitters` buy path.
3. **Compare the live place's HUD scripts against v650.** In the live place, check `HudLayout`,
   `Shop`, `HudNotices`, `FieldBag`, `Outfitters` and every HUD/Shop caller (search for
   `HudLayout`, `HudNotices`, `FieldBag`, `Outfitters` in the place scripts). If the live
   `HudLayout` is not byte-for-byte v650's 140-key file, or `Shop` is the old 12 December copy, or
   `HudNotices`/`FieldBag`/`Outfitters` are missing or older than v650, our save overwrote them.
4. **Restore Boofy's v650 versions in live Studio Edit mode.** For each overwritten script, open the
   same path in the live place and replace its `Source` with the v650 `Source` copied in step 2. If a
   place-only script is missing, recreate it under the same parent with the same class and name and
   paste the v650 `Source`. Restore the `Shop` and `Outfitters` buy path as one unit: if either
   changed from v650, put both back to v650 and check the caller that invokes the purchase.    Do not
   create `HudNotices` or `Outfitters` in `src`, and do not write the old repo copies of
   `HudLayout.luau`, `Shop.luau` or `FieldBag.luau` into the place.
5. **Save and prove in Play.** Save the restored place as the next version in Studio (version notes:
   `restore Boofy v650 HUD HudLayout + Shop/Outfitters`). Start Play (F5), and in Output confirm no
   `HudLayout`/`HudNotices`/`FieldBag`/`Shop`/`Outfitters` errors. On screen: the HUD bar and buttons
   load, a `HudNotice` appears, `FieldBag` opens and shows items, `Shop` opens, `Outfitters` opens and
   a buy succeeds (shards spend once and the item/tier is granted). Stop and start Play once more to
   prove a fresh server loads the saved v650 scripts. Only after that publish/restart servers as
   usual.
6. **Report and reconcile.** Post one board line with the new place version and the Play proof. After
   the proof, copy the v650 versions back into the repo `src` as an explicit named build-chat change
   (only the files changed this pass) and commit; until then the old repo copies stay untouched and
   are never pushed. The repair is done only when live Play shows the HUD, `HudNotices`, `FieldBag`,
   `Shop` and `Outfitters` all working from v650.

## 7. Never use Version History in the live session

Never use Studio's Version History window while the live BETA place is open in the same session.
Clicking through it can put an old copy into the open place, so the session shows old work and the
next save writes it back. Open an old version in a second Studio session or read it from the place
export, and copy script text only. Never press Restore and never save that copy. If a window looks
old, check the title and `game.PlaceId`; close a local copy without saving and reopen the cloud
place. Never save a session you did not open from the cloud place this session. The guard cannot read the
window title, so a copy that keeps the cloud ids still passes; the title check stays manual. Full
rule: `docs/VERSION-HISTORY.md`.

## 8. What can write the place, and what the guard covers

`tools/deploy.py`, `tools/beta_push.py` and `tools/beta_bridge.py` read `game.PlaceId` and
`game.GameId` before the first write and refuse unless they are `102583151469622` and `10783977372`.
`beta_bridge.py` caches the ids once per process and checks only `execute_luau` with `Edit` and
`save_place`; reads are exempt: `get_studio_state`, `script_search`, `list_place`, `screen_capture`,
`list_roblox_studios`, `get_console_output`, the version-history reads, and `Server` or `Client`
`execute_luau`. The only bypass is the named `--allow-non-beta` flag, which prints a loud line; it
may not be used for BETA.

| tool | can it change the place? | guard |
| --- | --- | --- |
| `tools/deploy.py push` | yes, writes `Source` | covered before the first file |
| `tools/beta_push.py` | yes, writes `Source` | covered in `main` and in `push_one` |
| `tools/p142.py`, `p139push.py`, `p140push.py`, `p141.py`, `p146.py`, `p147.py`, `p148.py`, `p154.py` | yes, through `beta_push.push`; some also create modules through the raw bridge | the `push` step is covered; the create step is not, so do not run them on a local copy |
| `tools/p160_proof.py`, `tools/juice_shots.py` | yes, create temporary modules or parts, then push sources | covered through `beta_bridge.call` for `Edit` and save; `Server` and `Client` runtime calls are exempt. Proof only, never save |
| `tools/beta_bridge.py` | yes, `luau` with `Edit` and `save` can change the place | covered in `call`: the ids are read once per process and cached; the refusal names `StudioId` and `PlaceId`; `--allow-non-beta` is loud and banned for BETA |
| `tools/p146proof2.luau`, `tools/p146standin.luau`, `tools/probe/*.luau` | yes, when run through `beta_bridge.py` with `Edit`; they create or destroy parts | covered when run with `Edit`; `Server` and `Client` runtime runs are exempt. Proof only |
| `scripts/place_scripts.py` | no: reads an export and writes local files | no guard needed |
| `scripts/src_sync.py` | no: writes repo files only | no guard needed |
| `scripts/place_snapshot.py take` | no: reads a local JSON and writes a local snapshot | no guard needed |
| `tools/p142_parts_export.py`, `tools/place_manifest.py` | no: read the place and write local JSON | no guard needed |

## 9. A false refusal looks different from a real one

A real local-copy refusal prints `PlaceId=0 GameId=0`. A false refusal from a cloud window prints
`PlaceId=0` or `PlaceId=?` with `GameId=10783977372`, or `Name=could not read: ...`. The guard names
the `StudioId` and `PlaceId` and stops; it does not write and it does not block silently. Do not use
`--allow-non-beta` to get past this. Close the window, reopen the cloud place, and retry.

One line to read: **`PlaceId=0 GameId=0` is a local copy; `PlaceId=0` or `PlaceId=?` with
`GameId=10783977372` is a false refusal from the cloud window.**
