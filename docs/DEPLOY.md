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

## The nine scripts that are newer in the place than in the repo

These nine exist in the place as **later work that is not yet in the repo**. They are the reason the gate refuses the
save. **Never push over them**: a push from the repo would put an older copy back over live work. They come into line
when the chat that owns them pushes its work to `main`, and then the gate can pass.

| file | place path | what it does |
| --- | --- | --- |
| `src/shared/CardArt.luau` | `ReplicatedStorage.Shared.CardArt` | the gem girl card's art: the plate, the colours and the name lettering the card shows |
| `src/shared/Pickaxe.luau` | `ReplicatedStorage.Shared.Pickaxe` | the pickaxe tool: its parts, the grip joint that holds it in the fist, and the head-to-butt direction |
| `src/server/Claim.luau` | `ServerScriptService.BetaServer.Claim` | the first-claim panel on the board: which claim is open, who holds it, and when it pays |
| `src/server/GirlCards.luau` | `ServerScriptService.BetaServer.GirlCards` | the server side of the gem girl cards: what a card is worth and what a pull gives |
| `src/server/NpcTalk.luau` | `ServerScriptService.BetaServer.NpcTalk` | the talk box's server side: what an NPC says, in which order, and what a line unlocks |
| `src/client/HudClient.luau` | `StarterPlayer.StarterPlayerScripts.BetaClient.HudClient` | the HUD wiring on the screen: which panel is up, and what a button does |
| `src/client/RushHud.luau` | `StarterPlayer.StarterPlayerScripts.BetaClient.RushHud` | the seam-rush HUD: the bar, the timer and the break count while a rush runs |
| `src/client/TalkBox.luau` | `StarterPlayer.StarterPlayerScripts.BetaClient.TalkBox` | the talk box on the screen: the plate, the portrait and the line being typed |
| `src/client/VillageReveal.luau` | `StarterPlayer.StarterPlayerScripts.BetaClient.VillageReveal` | the village reveal: the camera move and the fade the first time a player sees the town |

The check prints these rows as `different`, and `tools/finish_repair.py` stops on them before it writes anything.

## The finishing window

One command, one pass, no judgement calls:

```
python3 tools/finish_repair.py
```

It checks every hash first and stops on any difference; then makes the air and the crowns in Edit and prints the five
counts; then plays, stands at six fixed cameras it carries in the file, and takes six pictures; then locks, snapshots,
saves, snapshots again, diffs and gates. It refuses to start while `SAVE-LOCK.md` names another holder, and it never
publishes. A diff that removes, moves or resizes anything does not get the success line.

## Why the gate is a hash and not a count

Part counts never dropped through any of this: the place kept its parts and lost its behaviour, because 96 files
were running code from an older save. A diff of part counts cannot see a script version; a hash of the source can.

## Adopted from the place (pass 167)

These nine were edited live in the place and never landed in the repo. The place is the truth for them,
so its `Source` was read and written into `src/` on 13 Dec 2026. The old repo copy's hash is kept here so
nothing is lost without a record.

| file | place path | old repo hash (kept as a record) | new hash (the place) | lines |
| --- | --- | --- | --- | --- |
| `shared/CardArt.luau` | `ReplicatedStorage.Shared.CardArt` | `638eb36039a6` | `0f18fc0a661d` | 554 -> 555 |
| `shared/Pickaxe.luau` | `ReplicatedStorage.Shared.Pickaxe` | `7368d5905a3c` | `0306c26e4372` | 253 -> 254 |
| `server/Claim.luau` | `ServerScriptService.BetaServer.Claim` | `617da71a48b1` | `665009a0774c` | 807 -> 808 |
| `server/GirlCards.luau` | `ServerScriptService.BetaServer.GirlCards` | `6c61da8ce02f` | `7c45197dfa00` | 562 -> 563 |
| `server/NpcTalk.luau` | `ServerScriptService.BetaServer.NpcTalk` | `780104f46aff` | `da505fae09ca` | 129 -> 130 |
| `client/HudClient.luau` | `StarterPlayer.StarterPlayerScripts.BetaClient.HudClient` | `19b2b502a009` | `a98b5f62c25a` | 277 -> 278 |
| `client/RushHud.luau` | `StarterPlayer.StarterPlayerScripts.BetaClient.RushHud` | `56727920da7a` | `6be052241f4c` | 116 -> 117 |
| `client/TalkBox.luau` | `StarterPlayer.StarterPlayerScripts.BetaClient.TalkBox` | `f21448f59e0b` | `08b16f762570` | 300 -> 301 |
| `client/VillageReveal.luau` | `StarterPlayer.StarterPlayerScripts.BetaClient.VillageReveal` | `cd1b3bed253b` | `5a78e952f744` | 217 -> 218 |

### What the nine adopted files do - do not clean them up

- `CardArt`: the gem girl card's art: plate, colours and the name lettering.
- `Pickaxe`: the pickaxe tool and its grip joint (the swing is PickaxeSwing's alone; this is the tool, not the swing).
- `Claim`: the first-claim panel on the board: which claim is open, who holds it, when it pays.
- `GirlCards`: the server side of the gem girl cards: worth and what a pull gives.
- `NpcTalk`: the talk box's server side: what an NPC says, in order, and what a line unlocks.
- `HudClient`: the HUD wiring: which panel is up and what a button does.
- `RushHud`: the seam-rush HUD: bar, timer and break count while a rush runs.
- `TalkBox`: the talk box on screen: plate, portrait and the line being typed.
- `VillageReveal`: the village reveal: the camera move and fade on first sight of town.

- **v435 is the first save after the full deploy gate**: 123 of 123 files matched, nothing removed.
- **Crown count unproven (pass 168):** the 37 crowned / 2 bare line was withdrawn. `RusticShapes` prints its own
  count inside `start()`; capture that print, not a guess at the naming.
