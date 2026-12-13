# Movement clips, pass 172

The owner asked for moving clips, matched frame for frame to his own mp4s and sheets.

## What the tunnel allows

One still costs about 1.35 s through the bridge. A burst of 15 stills a second is **not possible**: the fastest
honest clip here is **0.74 stills a second**, so every mp4 below is encoded at `-framerate 1/1.35` and plays at the
real time it was taken, not slowed down to look smooth. A 0.667 s pickaxe swing falls between two stills.

## The grip

The pickaxe was never unwelded. The weld is the place's own `HGGrip` Motor6D on `RightHand` to the tool `Handle`;
the check looked for `RightGrip` and read false. Read in Play, server side:
`tool Wood Pickaxe | HGGrip true | Part0 RightHand | Part1 Handle | welded true`.

## The clips

| Clip | File | Still count |
|---|---|---|
| idle, arms down | `captures/p172-idle.mp4` | 18 |
| walk at 18 | `captures/p172-walk.mp4` | 18 |
| sprint at 26 | `captures/p172-sprint.mp4` | 18 |
| swing, 20 frames of clip | `captures/p172-swing.mp4` | 12 |

Strips of the same frames: `captures/p172-<name>-strip.png`. Stills: `captures/p172/`.

## What cannot be compared yet

`tools/clip_compare.py` needs **two mp4 files**. The owner's clips reached this chat as pictures (`a-8865-move.png`,
`f-8860-swing.png`), and neither sheet nor an mp4 of his is in the repository, so the two-row comparison has not run.
It needs his mp4s (or the sheets) committed to `captures/ref/` first.
