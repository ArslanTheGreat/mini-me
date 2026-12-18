# NPC audit - pass 9 on the v794 baseline (2026-12-18, BUCK)

**Status: IN PROGRESS - TEST ONLY, 0 Studio Play frames.** No save, no publish.
`SAVE-LOCK.md` read only, never edited. Pass 9 keeps R6 only, joint C0 only, never
`Right Shoulder.Transform`, no R15, no Boofy read-only file edit and no other lane edit.
Proof rows below are added per round; Studio Play stays owed on TahaLaptop.

## Rounds

## Round 1 - People.build keeps the caller cfg

- **Fault / gap:** People.build rewrote the caller's cfg table (`cfg.id = idText`, `cfg.accent = nil`, `cfg.hair = nil` and the fallback writes), so a shared folk config lost its original id and face colours after one build. Fix: keep trimmed id, accent and hair in locals; use idText for model name, PersonId and PersonName and resolved accent/hair in faceOn.
- **Test:** `scripts/test/test_npc_pass9_round01.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames. Commit `70d8abef`.

## Round 2 - People.stand, sit and walkLoop refuse a non-Model

- **Fault / gap:** People.stand, People.sit and People.walkLoop read model:FindFirstChild or model:IsA before checking the argument, so a nil or non-Model argument errored. Fix: each function returns nil for a missing or non-Model argument; walkLoop checks before any model read.
- **Test:** `scripts/test/test_npc_pass9_round02.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames. Commit `731cbe7d`.

## Round 3 - walkLoop snapshots its waypoint list

- **Fault / gap:** People.walkLoop stored the caller's waypoint table by reference, so a later caller edit changed the walker's path or left entry.index past the list. Fix: copy each waypoint into a fresh path table of Vector3 values and use that table for the entry and MoveTo.
- **Test:** `scripts/test/test_npc_pass9_round03.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames. Commit `731cbe7d`.

## Round 4 - heartbeat ignores a malformed player root

- **Fault / gap:** The People heartbeat read hrp.Position from any HumanoidRootPart and did arithmetic on it, so a malformed or nil Position crashed the whole NPC loop. Fix: read pos = hrp and hrp.Position, require finite X/Y/Z and a finite distance before using it as the nearest player.
- **Test:** `scripts/test/test_npc_pass9_round04.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames. Commit `731cbe7d`.

## Round 5 - animateIdle skips a destroyed or missing root

- **Fault / gap:** animateIdle read entry.root.Position directly for attentive breathing and head look, so a stander whose HumanoidRootPart was gone errored every heartbeat. Fix: compute rootPos only from a parented root with finite Position and use it for attentive and head look.
- **Test:** `scripts/test/test_npc_pass9_round05.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames. Commit `731cbe7d`.

## Round 6 - People turnBody rejects non-finite targets and home look

- **Fault / gap:** People.turnBody read root.Position, nearest and entry.home.LookVector directly, so a bad home CFrame or non-finite target wrote a NaN root CFrame. Fix: require a finite root Position, finite nearest dx/dz and a finite horizontal home LookVector before building the target.
- **Test:** `scripts/test/test_npc_pass9_round06.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames. Commit `7ffe3da5`.

## Round 7 - People blinkEyes skips destroyed eye frames and bad timing

- **Fault / gap:** People.blinkEyes wrote Size on every stored eye frame even after the face was destroyed, and used non-finite entry clock or phase in the cycle. Fix: sanitize clock and phase with finite() and write only eye frames that still have a Parent.
- **Test:** `scripts/test/test_npc_pass9_round07.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames. Commit `7ffe3da5`.

## Round 8 - People.build sanitizes slashes in talk lines

- **Fault / gap:** People.build stored a line containing a slash verbatim and NpcTalk uses ' / ' as its line delimiter, so one line with a slash split into two speaker lines. Fix: replace '/' with '-' in each trimmed talk line before dedupe and PersonLine join.
- **Test:** `scripts/test/test_npc_pass9_round08.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames. Commit `7ffe3da5`.

## Round 9 - TownFolk.floorAt rejects a non-finite hit height

- **Fault / gap:** TownFolk.floorAt returned hit.Position.Y with no finite check, so a non-finite raycast hit height reached findSpot and placed a person at a bad coordinate. Fix: require hit and hit.Position and a finite numeric Y before returning the floor height.
- **Test:** `scripts/test/test_npc_pass9_round09.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames. Commit `7ffe3da5`.

<!-- NEXT-ROUND -->
