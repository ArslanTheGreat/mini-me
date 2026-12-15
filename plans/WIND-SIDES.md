# WIND SIDES

> **Before you start:** read [docs/WORKTREE-SYNC.md](../docs/WORKTREE-SYNC.md) and sync this worktree to `origin/main`.

Spec only. No game code. Wind moves to the sides of the body.

## 1. Today's shape
- Three rings round the root: head `Y = +2.6`, chest `Y = +1.7`, waist `Y = +0.8` studs.
- Each ring has 4 emit points: front, left, right, back. Streaks today: head 2 per point (8), chest 3 per point (12), waist 3 per point (12). Total 32.
- Sides today: 16 streaks (left 8, right 8). Back points today: 8. Front points today: 8.

## 2. The new split
- Head 8: front 0, left 3, right 3, back 2.
- Chest 12: front 0, left 5, right 5, back 2.
- Waist 12: front 0, left 5, right 5, back 2.
- New totals: sides 26 (left 13, right 13), back 6, front 0. Still 32. Ring totals 8/12/12 stay.
- Side offsets: push left and right points 0.3 studs outward from the ring radius: head ±1.6, chest ±2.0, waist ±2.2 studs from the root centre. Streaks sit along the body, not inside it. Back points stay at ring radius 1.3/1.7/1.9 behind the root.

## 3. Direction
- All points fire straight back along flat `-MoveDirection`, parallel to each other. No outward fan, no spread and no drag. Air passes the body; it does not come from behind it.

## 4. Size and feel
- Side streaks longer and brighter than now: `Size` 0.16 -> 0.30 -> 0.04, `Transparency` 0 -> 0.5 -> 1, `LightEmission` 0.25 -> 0.55; colour `#EEF8FF` stays.
- Back streaks keep the current look: `Size` 0.12 -> 0.20 -> 0.04, `LightEmission` 0.25. Speed 42-58 backward and life 0.42-0.58 s stay.
- Small boost: burst speed 29 -> 31 for the same 0.53 s, through the same burst path only. That adds 1.06 studs per burst. Steady walk and sprint get no boost.

## 5. Must not change
- Walk 18, sprint 26, burst 0.53 s, locked turn, and the 32-streak budget.
- Camera: no roll and no bank. FOV kick: same +4° push and same ease-back timing.
- Sound: `rbxasset://sounds/swordslash.wav`, volume 0.25, playback 0.7.
- Boofy's files: `HudLayout`, `Shop`, `Outfitters`, `HudNotices`, `FieldBag`, `FootDust`, `Boot`. No new part or emitter per burst.

## 6. Proof
- One chase frame and one side frame at about 0.1 s after the burst press: streaks on both sides of the body in both views.
- Print the counts: head 0/3/3/2, chest 0/5/5/2, waist 0/5/5/2; sides 26, back 6, front 0, total 32.
- Print walk 18, sprint 26, burst 31 for 0.53 s; FOV push +4° unchanged; `HG_WindBursts == 1` after one press and after a 2 s hold.
- At 0.6 s after the press: 0 live particles.
