# 8865 — what these frames are, and what can be measured off them

Source: `8865-sheet.png` (13 panels) and `8865-big.png` (22 panels), the owner's
"Realistic 8 Directional Movement" demo. Read on 14 Dec 2026.

## The sheet is not one walk cycle

The panels carry a playback clock: `0:10, 0:20, 0:30, 0:40, 0:50, 1:00, 1:10, 1:20,
1:30`, ten seconds apart. They are **stills ten seconds apart across a 1:39 video**, not
14 consecutive frames of a single cycle at 30 fps. Between them the character turns and
changes direction; the panels that show a stride are different directions of travel, not
different phases of one stride.

So a per-frame table — hip angle, arm angle, lean, head height, foot lift for each of 14
frames — **cannot be measured from these pictures**. What each panel does give is a shape
and a facing, which is enough to read the silhouette and the garment, not to write degrees.

## What the panels do show

| panel | clock | shape |
|---|---|---|
| 1-2 | 0:10, 0:20 | upright, both legs together, arms at the sides — standing |
| 3 | 0:30 | upright, both legs together, arms slightly out — standing |
| 4-5 | 0:40, 0:50 | one leg forward and lifted, arms apart — mid stride, turning |
| 6 | 1:00 | legs apart, near leg forward — mid stride |
| 7 | 1:10 | legs apart, far leg forward, body turned away — mid stride, back view |
| 8-10 | 1:20-1:40 | legs apart, arms out from the trunk — mid stride |
| 11-13 | 1:50-2:10 | legs together again — the stride closing |

Read across the stride panels: the **legs separate by roughly one thigh width**, the
**arms stay clear of the trunk**, and the **torso stays near upright** — the lean is small
at this speed. The head is level in every panel.

## The garment, read off the same frames

- **torso front: white** (shirt or apron front)
- **back and sleeves: dark charcoal, near black**
- **hands: white**, and they read as separate white blocks at the end of each sleeve
- **legs: grey-blue denim**
- **shoes: white**, a clear white block below each leg
- **hair: ginger**, short, swept up at the front

Our build today is the opposite on the torso: **black all over with a white collar plate at
the neck**, navy legs, no white shoes, no white hands. That is the largest single difference
from the clip, and it is visible before any pose question.

## What is needed for the per-frame table

One continuous capture of a single stride, 12-16 consecutive frames at 30 fps, same facing,
same direction — a video of two to four paces. With that the seven columns can be measured
and `MoveClip` can take one key per frame.
