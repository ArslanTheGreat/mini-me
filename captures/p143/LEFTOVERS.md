# Pass 143 - the three leftovers, saved on BETA

Compiled 2026-12-15 from the `BOARD-BUFFY.md` heading of 2026-12-12 23:50 (`fc13c15`), the
`SAVE-LOCK.md` note added in `8c1bdca`, the commits named below, and `captures/p142/TOWN-CLEAN.md`.
The original pass note was never pushed, and no new pictures were taken for this record.

Three TeamCreate saves on BETA, each with the snapshot gate passed. Nothing was published.

| save | what changed | what the record says | commit |
| --- | --- | --- | --- |
| BETA **v365** | NPC floor fix | 6 of 9 people at gap 0.00; floors 0.03 and 6.00 measured | `a788a5e` (`People.luau` fix and `captures/p142`); save record `fc13c15` |
| BETA **v366** | duplicate floor parts | 129 duplicate floor parts deleted from 43 stacks; duplicate count 0 | `8c1bdca` (commit message and SAVE-LOCK note) |
| BETA **v367** | cutting house floor | `HG_CuttingHouse` set down from +1.70 above the deck to -0.30 into it | `8c1bdca` (`CuttingHouse.luau` and SAVE-LOCK) |

## What was left

- One of four trim joints on the cutting house was closed; three were refused because the trim is
  under 0.8 studs across the joint.
- W02: 1 hanging model (`LanternFungus`, 2.4), 0 trees, 0 invisible, 0 empty textures, 0 duplicates.
- W03: 7 hanging models (lanterns and architraves, 8.4 to 60.0 up), 0 trees, 0 invisible, 0 empty
  textures, 0 duplicates.
- The 35 patch pairs and 5,834 partial floor pairs are by design and were left alone.

## Where this sits

`SAVE-LOCK.md` in `8c1bdca` records: "Pass 143 already saved v365, v366 and v367 under its own lock,
gate ACK three times." The next pass (144) moved the lanterns and the window planes; its record is
`captures/p144/LANTERNS-SEAMS-FLICKER.md`.
