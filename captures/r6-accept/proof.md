# R6 acceptance Play proof - 2026-12-16

Capture folder: `captures/r6-accept/`
Source: owner's real Play proof report, recorded 2026-12-16 04:45 UTC.
Note: the frame images are not in this workspace; this file holds the exact report as received.

## Pass (5 rows)

- Row 1 Stock R6 body: `RigType R6`, 7 stock parts, no extra blocks.
- Row 2 Owner's own look: shirt, pants and both accessories match, same after respawn.
- Row 5 Legs never pass the torso in walk or sprint.
- Row 6 Walk and sprint show with real stride frames.
- Row 8 No trail and no aura.

## Fail (1 row, open, not passed)

- Row 7 Pickaxe swings three hits on a click: stages 1 to 3 run with three contacts logged, but the
  pickaxe swing is not visible; the arm stays idle in every frame. Likely the swing writes
  `Right Shoulder.Transform` and the animator overwrites it.

## Not marked passed (4 rows)

- Row 3 No fake hair or collar blocks: not counted as a separate pass; no fake hair, collar or
  painted-colour objects existed in the place copy.
- Row 4 No fixed jacket or white glove or shoe colours: not counted as a separate pass; no
  painted-colour objects existed in the place copy.
- Row 9 Pickaxe stays in the right hand: not marked passed by this proof.
- Row 10 Swing works after a respawn: the respawn look matched, but the swing after respawn could
  not show because the swing is not visible.

## Dressing note

No fake hair, collar or painted-colour objects existed in the place copy, so the mashup on the
owner's screen must have come from the build script that ran before `5f83ead`. The repo
`BlockyBody.luau` and `StarterCharacter.rbxmx` are clean. The repo holds no current v700 place
description or export, only 12 Dec binary snapshots, so the saved place could not be read here.
`SAVE-LOCK.md` records BETA saved v700 at 03:21 UTC, not published (published stays v681). The
dressing could still live in the saved place's old `ServerScriptService.BetaServer.BlockyBody`
script source, in an older saved/published version (published v681 is from 2026-12-15 19:01 UTC,
before `5f83ead`), or in an old Studio/Team Create window or version history/backup of that old
script.
