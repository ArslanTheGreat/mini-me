# NPC pass 2 proof folder (TEST ONLY, 0 Play frames)

Status: **TEST ONLY** (pass 2 code/tests commit `d6313f6e`). No Studio Play was run for NPC pass 2; Studio and the bridge were left to the sync chat and `SAVE-LOCK.md` was read only (not edited). No save, no publish.

Frames owed when Studio is free; save them in this folder:

- `01-boot-console.png` - casts/talk boot prints and zero Output errors.
- `02-folk-look.png` - 9 blocky R6 folk with flat classic clothing, no head names, no R15, no welded tools.
- `03-folk-spacing.png` - standers >=10 studs apart, clear floor and lanes, walkers on floor.
- `04-talk-open.png` - generic Villager prompt opens box, name revealed only after talking.
- `05-talk-reopen-close.png` - manual close then fresh reopen, second press closes, hidden girls have no prompt.
- `06-quest-prompt.png` - Guidance prompt enabled/wired and accept works.
- `07-idle-turn-walk.png` - C0 idle sway/head/body turn and walker gait; no `.Transform` writes.
- `08-talkbox-respawn-walk.png` - humanoid appearing after open gets speed back on close.

Checklist details are in `docs/NPC-AUDIT-PASS2.md`. TEST ONLY; no screenshot is Play proof until captured in real Studio Play.
