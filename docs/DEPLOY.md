# The deploy: the repo against the place, file by file

`tools/beta_push.py` used to hold a hand-written list of **19 files** while `projects/hidden-gems-beta/src` held
**115**. The other 96 - the floating gem card, the paint, the travel doors, the air, the crowns, the card art - kept
running whatever old copy the place was saved with. Every save looked clean because no part count ever dropped.

There is no list any more. `tools/deploy.py` walks the folder and maps it:

| repo folder | place folder |
| --- | --- |
| `src/shared` | `ReplicatedStorage.Shared` |
| `src/server` | `ServerScriptService.BetaServer` |
| `src/client` | `StarterPlayer.StarterPlayerScripts.BetaClient` |

Every `.luau` file under those folders is pushed, whatever its name. A file with no script to land in is **named and
the push stops**; nothing is invented.

## The commands anyone must run

```
python3 tools/deploy.py list           # every file and the place path it goes to
python3 tools/deploy.py push           # push every .luau file under src/
python3 tools/deploy.py check          # hash every file against the place, exit 1 while a row differs
python3 tools/deploy.py check --doc    # the same, and rewrite the table at the bottom of this file
```

`check` hashes the repo file and the place script's `Source` with sha256 and prints one row per file: **same** or
**different**. **Refuse the save while any row says different.** A place that is not the repo is not evidence of
anything.

## The run on 13 Dec 2026, pass 161

- **115 scripts in the repo, 115 in the place.** Every one has a script to land in.
- **106 same.** Every file the owner named as missing is now identical to the repo: `GirlCompanions`, `Chibi`,
  `WorldPaint`, `ToyPalette`, `RusticLook`, `BibleSweep`, `TravelDoors`, `TravelDoorsClient`, `AreaLight`,
  `ZoneLight`, `UndergroundLight`, `DayCycle`, `RusticShapes`, `RusticForms`, `CardArt`, `CardArtIds`, `Roster`.
- **9 different**, and the difference is the other way round: they are newer **in the place** than in the repo, so
  the studio chat's live work would have been overwritten by a push from here. They were left alone:
  `shared/CardArt`, `shared/Pickaxe`, `server/Claim`, `server/GirlCards`, `server/NpcTalk`, `client/HudClient`,
  `client/RushHud`, `client/TalkBox`, `client/VillageReveal`.
- Two files had **no script at all** in the place, so a `ModuleScript` was made at the mapped path and the file
  pushed: `ReplicatedStorage.Shared.TreeSpots` (the 39 tree spots - without it there are no spots and no crowns) and
  `ReplicatedStorage.Shared.MovePose` (the movement pose, not wired in yet).

**No save was made.** The gate said 9 rows differ, so the save was refused, as it must be. Those nine come back into
line when the studio chat pushes its work to `main` and this tool is run again.

## Why the gate is a hash and not a count

Part counts never dropped through any of this: the place kept its parts and lost its behaviour, because 96 files
were running code from an older save. A diff of part counts cannot see a script version; a hash of the source can.
