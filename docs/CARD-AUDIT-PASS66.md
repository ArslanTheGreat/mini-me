# Card Audit Pass 66 - close pairs, tap chain, no prompt flicker, overlap report and old save

TEST ONLY: 0 Studio Play frames, no Studio writes, no save, no publish. Card audit pass 66 stays in CardArt, GirlCardsClient, GirlCompanions, GirlCards, FindTruth, FindGround and Roster plus their tests. Boofy HUD files, Pickaxe.luau, Tools.luau, PickaxeJuice.luau, card art, Gemkin data, movement and mine are untouched. BETA and map copies are byte-identical. Outside-lane Save.hydrate non-table cards, HG_TalkOpen no writer and HUD toast 16 against server 14 (server 14 is right) remain reported only.

Base: `12aa81c6b` (card pass 65). Target 1 and Target 2 numbers use the 29 non-mine finds only; the mine stays out of scope.

## Target 1 - one tap each in turn on the closest pair (anwe and coby, 5 studs)

Closest pair: `anwe` at `(4064.0, 0.0, 798.0)` and `coby` at `(4069.0, 0.0, 798.0)`, 5.00 studs apart. Claim the nearer girl: the player stands on the anwe side, sees one prompt for `anwe`, taps it, and the server meets `anwe` once. In `Cards.meet` after push and persist, `refreshFindPrompt(player)` picks the next nearest un-met girl in radius and sets her prompt on the same tap response, so the `coby` prompt appears at once without walking away and back. Then claim her too: tap `coby`; both are met, each paid once. `awardFirstFind` runs only on the false to true transition in `Cards.meet`; repeat meet returns early and `takeFind` returns false when already met, so no second payment. One prompt at a time stays true.

## Target 2 - no prompt flicker while standing still between two close finds

`watchFinds` now keeps the current prompt while that girl is still un-met and in radius, unless the other girl is closer by `PROMPT_SWITCH_MARGIN = 1.5` studs. The setter only writes `HG_FindPrompt` when the id changes, so the client does not redraw the same prompt. Stand still between `anwe` and `coby` at the midpoint and check 120 ticks with small 0.05 stud jitter: the prompt settles on one girl and stays there, with no frame by frame switching.

## Target 3 - overlap report (report only; no placement moved)

All 59 pairs under 14 studs overlap, and all 59 are close enough to confuse a player at the 14 stud meet radius. A recommended minimum spacing: 28 studs, which is twice the 14 stud meet radius, so no point is within 14 studs of two find spots. At that minimum, 94 pairs among the 29 non-mine spots would need to move (the 59 overlapping pairs below plus 35 pairs between 14 and 28 studs). This is report only and no placement moved.

### All 59 overlapping pairs (under 14 studs)
- `anwe` plaza (4064.0, 0.0, 798.0) and `coby` plaza (4069.0, 0.0, 798.0) are 5.00 studs apart | confusing at 14
- `bess` plaza (4044.0, 0.0, 798.0) and `ivo` plaza (4049.0, 0.0, 798.0) are 5.00 studs apart | confusing at 14
- `bess` plaza (4044.0, 0.0, 798.0) and `peg` plaza (4044.0, 0.0, 803.0) are 5.00 studs apart | confusing at 14
- `cass` street (3873.0, 0.0, 900.0) and `kit` street (3873.0, 0.0, 905.0) are 5.00 studs apart | confusing at 14
- `cass` street (3873.0, 0.0, 900.0) and `nell` street (3878.0, 0.0, 900.0) are 5.00 studs apart | confusing at 14
- `greta` plaza (4059.0, 0.0, 798.0) and `anwe` plaza (4064.0, 0.0, 798.0) are 5.00 studs apart | confusing at 14
- `ivo` plaza (4049.0, 0.0, 798.0) and `lune` plaza (4054.0, 0.0, 798.0) are 5.00 studs apart | confusing at 14
- `kit` street (3873.0, 0.0, 905.0) and `sook` street (3878.0, 0.0, 905.0) are 5.00 studs apart | confusing at 14
- `letty` street (3883.0, 0.0, 905.0) and `ria` street (3888.0, 0.0, 905.0) are 5.00 studs apart | confusing at 14
- `lune` plaza (4054.0, 0.0, 798.0) and `greta` plaza (4059.0, 0.0, 798.0) are 5.00 studs apart | confusing at 14
- `mara` street (3868.0, 0.0, 905.0) and `kit` street (3873.0, 0.0, 905.0) are 5.00 studs apart | confusing at 14
- `mica` cutting (4146.0, 0.0, 758.0) and `tavi` cutting (4151.0, 0.0, 758.0) are 5.00 studs apart | confusing at 14
- `mira` street (3883.0, 0.0, 900.0) and `letty` street (3883.0, 0.0, 905.0) are 5.00 studs apart | confusing at 14
- `mira` street (3883.0, 0.0, 900.0) and `pip` street (3888.0, 0.0, 900.0) are 5.00 studs apart | confusing at 14
- `nell` street (3878.0, 0.0, 900.0) and `mira` street (3883.0, 0.0, 900.0) are 5.00 studs apart | confusing at 14
- `nell` street (3878.0, 0.0, 900.0) and `sook` street (3878.0, 0.0, 905.0) are 5.00 studs apart | confusing at 14
- `pip` street (3888.0, 0.0, 900.0) and `hild` street (3893.0, 0.0, 900.0) are 5.00 studs apart | confusing at 14
- `pip` street (3888.0, 0.0, 900.0) and `ria` street (3888.0, 0.0, 905.0) are 5.00 studs apart | confusing at 14
- `pippa` cutting (4136.0, 0.0, 758.0) and `tove` cutting (4141.0, 0.0, 758.0) are 5.00 studs apart | confusing at 14
- `sook` street (3878.0, 0.0, 905.0) and `letty` street (3883.0, 0.0, 905.0) are 5.00 studs apart | confusing at 14
- `tavi` cutting (4151.0, 0.0, 758.0) and `june` cutting (4156.0, 0.0, 758.0) are 5.00 studs apart | confusing at 14
- `tove` cutting (4141.0, 0.0, 758.0) and `mica` cutting (4146.0, 0.0, 758.0) are 5.00 studs apart | confusing at 14
- `wrenna` street (3868.0, 0.0, 900.0) and `cass` street (3873.0, 0.0, 900.0) are 5.00 studs apart | confusing at 14
- `wrenna` street (3868.0, 0.0, 900.0) and `mara` street (3868.0, 0.0, 905.0) are 5.00 studs apart | confusing at 14
- `sera` tree (4160.0, 33.8, 786.0) and `dora` tree (4160.0, 33.6, 779.0) are 7.00 studs apart | confusing at 14
- `cass` street (3873.0, 0.0, 900.0) and `mara` street (3868.0, 0.0, 905.0) are 7.07 studs apart | confusing at 14
- `cass` street (3873.0, 0.0, 900.0) and `sook` street (3878.0, 0.0, 905.0) are 7.07 studs apart | confusing at 14
- `hild` street (3893.0, 0.0, 900.0) and `ria` street (3888.0, 0.0, 905.0) are 7.07 studs apart | confusing at 14
- `ivo` plaza (4049.0, 0.0, 798.0) and `peg` plaza (4044.0, 0.0, 803.0) are 7.07 studs apart | confusing at 14
- `mira` street (3883.0, 0.0, 900.0) and `ria` street (3888.0, 0.0, 905.0) are 7.07 studs apart | confusing at 14
- `mira` street (3883.0, 0.0, 900.0) and `sook` street (3878.0, 0.0, 905.0) are 7.07 studs apart | confusing at 14
- `nell` street (3878.0, 0.0, 900.0) and `kit` street (3873.0, 0.0, 905.0) are 7.07 studs apart | confusing at 14
- `nell` street (3878.0, 0.0, 900.0) and `letty` street (3883.0, 0.0, 905.0) are 7.07 studs apart | confusing at 14
- `pip` street (3888.0, 0.0, 900.0) and `letty` street (3883.0, 0.0, 905.0) are 7.07 studs apart | confusing at 14
- `wrenna` street (3868.0, 0.0, 900.0) and `kit` street (3873.0, 0.0, 905.0) are 7.07 studs apart | confusing at 14
- `brannoc` tree (4132.5, 23.0, 786.0) and `ode` tree (4140.5, 23.0, 786.0) are 8.00 studs apart | confusing at 14
- `orla` tree (4124.0, 23.0, 786.0) and `brannoc` tree (4132.5, 23.0, 786.0) are 8.50 studs apart | confusing at 14
- `bess` plaza (4044.0, 0.0, 798.0) and `lune` plaza (4054.0, 0.0, 798.0) are 10.00 studs apart | confusing at 14
- `cass` street (3873.0, 0.0, 900.0) and `mira` street (3883.0, 0.0, 900.0) are 10.00 studs apart | confusing at 14
- `greta` plaza (4059.0, 0.0, 798.0) and `coby` plaza (4069.0, 0.0, 798.0) are 10.00 studs apart | confusing at 14
- `ivo` plaza (4049.0, 0.0, 798.0) and `greta` plaza (4059.0, 0.0, 798.0) are 10.00 studs apart | confusing at 14
- `kit` street (3873.0, 0.0, 905.0) and `letty` street (3883.0, 0.0, 905.0) are 10.00 studs apart | confusing at 14
- `lune` plaza (4054.0, 0.0, 798.0) and `anwe` plaza (4064.0, 0.0, 798.0) are 10.00 studs apart | confusing at 14
- `mara` street (3868.0, 0.0, 905.0) and `sook` street (3878.0, 0.0, 905.0) are 10.00 studs apart | confusing at 14
- `mica` cutting (4146.0, 0.0, 758.0) and `june` cutting (4156.0, 0.0, 758.0) are 10.00 studs apart | confusing at 14
- `mira` street (3883.0, 0.0, 900.0) and `hild` street (3893.0, 0.0, 900.0) are 10.00 studs apart | confusing at 14
- `nell` street (3878.0, 0.0, 900.0) and `pip` street (3888.0, 0.0, 900.0) are 10.00 studs apart | confusing at 14
- `pippa` cutting (4136.0, 0.0, 758.0) and `mica` cutting (4146.0, 0.0, 758.0) are 10.00 studs apart | confusing at 14
- `sook` street (3878.0, 0.0, 905.0) and `ria` street (3888.0, 0.0, 905.0) are 10.00 studs apart | confusing at 14
- `tove` cutting (4141.0, 0.0, 758.0) and `tavi` cutting (4151.0, 0.0, 758.0) are 10.00 studs apart | confusing at 14
- `wrenna` street (3868.0, 0.0, 900.0) and `nell` street (3878.0, 0.0, 900.0) are 10.00 studs apart | confusing at 14
- `cass` street (3873.0, 0.0, 900.0) and `letty` street (3883.0, 0.0, 905.0) are 11.18 studs apart | confusing at 14
- `hild` street (3893.0, 0.0, 900.0) and `letty` street (3883.0, 0.0, 905.0) are 11.18 studs apart | confusing at 14
- `lune` plaza (4054.0, 0.0, 798.0) and `peg` plaza (4044.0, 0.0, 803.0) are 11.18 studs apart | confusing at 14
- `mira` street (3883.0, 0.0, 900.0) and `kit` street (3873.0, 0.0, 905.0) are 11.18 studs apart | confusing at 14
- `nell` street (3878.0, 0.0, 900.0) and `mara` street (3868.0, 0.0, 905.0) are 11.18 studs apart | confusing at 14
- `nell` street (3878.0, 0.0, 900.0) and `ria` street (3888.0, 0.0, 905.0) are 11.18 studs apart | confusing at 14
- `pip` street (3888.0, 0.0, 900.0) and `sook` street (3878.0, 0.0, 905.0) are 11.18 studs apart | confusing at 14
- `wrenna` street (3868.0, 0.0, 900.0) and `sook` street (3878.0, 0.0, 905.0) are 11.18 studs apart | confusing at 14

### Pairs that would move at 28 stud minimum (94)
- `anwe` plaza (4064.0, 0.0, 798.0) and `coby` plaza (4069.0, 0.0, 798.0) are 5.00 studs apart | confusing at 14
- `bess` plaza (4044.0, 0.0, 798.0) and `ivo` plaza (4049.0, 0.0, 798.0) are 5.00 studs apart | confusing at 14
- `bess` plaza (4044.0, 0.0, 798.0) and `peg` plaza (4044.0, 0.0, 803.0) are 5.00 studs apart | confusing at 14
- `cass` street (3873.0, 0.0, 900.0) and `kit` street (3873.0, 0.0, 905.0) are 5.00 studs apart | confusing at 14
- `cass` street (3873.0, 0.0, 900.0) and `nell` street (3878.0, 0.0, 900.0) are 5.00 studs apart | confusing at 14
- `greta` plaza (4059.0, 0.0, 798.0) and `anwe` plaza (4064.0, 0.0, 798.0) are 5.00 studs apart | confusing at 14
- `ivo` plaza (4049.0, 0.0, 798.0) and `lune` plaza (4054.0, 0.0, 798.0) are 5.00 studs apart | confusing at 14
- `kit` street (3873.0, 0.0, 905.0) and `sook` street (3878.0, 0.0, 905.0) are 5.00 studs apart | confusing at 14
- `letty` street (3883.0, 0.0, 905.0) and `ria` street (3888.0, 0.0, 905.0) are 5.00 studs apart | confusing at 14
- `lune` plaza (4054.0, 0.0, 798.0) and `greta` plaza (4059.0, 0.0, 798.0) are 5.00 studs apart | confusing at 14
- `mara` street (3868.0, 0.0, 905.0) and `kit` street (3873.0, 0.0, 905.0) are 5.00 studs apart | confusing at 14
- `mica` cutting (4146.0, 0.0, 758.0) and `tavi` cutting (4151.0, 0.0, 758.0) are 5.00 studs apart | confusing at 14
- `mira` street (3883.0, 0.0, 900.0) and `letty` street (3883.0, 0.0, 905.0) are 5.00 studs apart | confusing at 14
- `mira` street (3883.0, 0.0, 900.0) and `pip` street (3888.0, 0.0, 900.0) are 5.00 studs apart | confusing at 14
- `nell` street (3878.0, 0.0, 900.0) and `mira` street (3883.0, 0.0, 900.0) are 5.00 studs apart | confusing at 14
- `nell` street (3878.0, 0.0, 900.0) and `sook` street (3878.0, 0.0, 905.0) are 5.00 studs apart | confusing at 14
- `pip` street (3888.0, 0.0, 900.0) and `hild` street (3893.0, 0.0, 900.0) are 5.00 studs apart | confusing at 14
- `pip` street (3888.0, 0.0, 900.0) and `ria` street (3888.0, 0.0, 905.0) are 5.00 studs apart | confusing at 14
- `pippa` cutting (4136.0, 0.0, 758.0) and `tove` cutting (4141.0, 0.0, 758.0) are 5.00 studs apart | confusing at 14
- `sook` street (3878.0, 0.0, 905.0) and `letty` street (3883.0, 0.0, 905.0) are 5.00 studs apart | confusing at 14
- `tavi` cutting (4151.0, 0.0, 758.0) and `june` cutting (4156.0, 0.0, 758.0) are 5.00 studs apart | confusing at 14
- `tove` cutting (4141.0, 0.0, 758.0) and `mica` cutting (4146.0, 0.0, 758.0) are 5.00 studs apart | confusing at 14
- `wrenna` street (3868.0, 0.0, 900.0) and `cass` street (3873.0, 0.0, 900.0) are 5.00 studs apart | confusing at 14
- `wrenna` street (3868.0, 0.0, 900.0) and `mara` street (3868.0, 0.0, 905.0) are 5.00 studs apart | confusing at 14
- `sera` tree (4160.0, 33.8, 786.0) and `dora` tree (4160.0, 33.6, 779.0) are 7.00 studs apart | confusing at 14
- `cass` street (3873.0, 0.0, 900.0) and `mara` street (3868.0, 0.0, 905.0) are 7.07 studs apart | confusing at 14
- `cass` street (3873.0, 0.0, 900.0) and `sook` street (3878.0, 0.0, 905.0) are 7.07 studs apart | confusing at 14
- `hild` street (3893.0, 0.0, 900.0) and `ria` street (3888.0, 0.0, 905.0) are 7.07 studs apart | confusing at 14
- `ivo` plaza (4049.0, 0.0, 798.0) and `peg` plaza (4044.0, 0.0, 803.0) are 7.07 studs apart | confusing at 14
- `mira` street (3883.0, 0.0, 900.0) and `ria` street (3888.0, 0.0, 905.0) are 7.07 studs apart | confusing at 14
- `mira` street (3883.0, 0.0, 900.0) and `sook` street (3878.0, 0.0, 905.0) are 7.07 studs apart | confusing at 14
- `nell` street (3878.0, 0.0, 900.0) and `kit` street (3873.0, 0.0, 905.0) are 7.07 studs apart | confusing at 14
- `nell` street (3878.0, 0.0, 900.0) and `letty` street (3883.0, 0.0, 905.0) are 7.07 studs apart | confusing at 14
- `pip` street (3888.0, 0.0, 900.0) and `letty` street (3883.0, 0.0, 905.0) are 7.07 studs apart | confusing at 14
- `wrenna` street (3868.0, 0.0, 900.0) and `kit` street (3873.0, 0.0, 905.0) are 7.07 studs apart | confusing at 14
- `brannoc` tree (4132.5, 23.0, 786.0) and `ode` tree (4140.5, 23.0, 786.0) are 8.00 studs apart | confusing at 14
- `orla` tree (4124.0, 23.0, 786.0) and `brannoc` tree (4132.5, 23.0, 786.0) are 8.50 studs apart | confusing at 14
- `bess` plaza (4044.0, 0.0, 798.0) and `lune` plaza (4054.0, 0.0, 798.0) are 10.00 studs apart | confusing at 14
- `cass` street (3873.0, 0.0, 900.0) and `mira` street (3883.0, 0.0, 900.0) are 10.00 studs apart | confusing at 14
- `greta` plaza (4059.0, 0.0, 798.0) and `coby` plaza (4069.0, 0.0, 798.0) are 10.00 studs apart | confusing at 14
- `ivo` plaza (4049.0, 0.0, 798.0) and `greta` plaza (4059.0, 0.0, 798.0) are 10.00 studs apart | confusing at 14
- `kit` street (3873.0, 0.0, 905.0) and `letty` street (3883.0, 0.0, 905.0) are 10.00 studs apart | confusing at 14
- `lune` plaza (4054.0, 0.0, 798.0) and `anwe` plaza (4064.0, 0.0, 798.0) are 10.00 studs apart | confusing at 14
- `mara` street (3868.0, 0.0, 905.0) and `sook` street (3878.0, 0.0, 905.0) are 10.00 studs apart | confusing at 14
- `mica` cutting (4146.0, 0.0, 758.0) and `june` cutting (4156.0, 0.0, 758.0) are 10.00 studs apart | confusing at 14
- `mira` street (3883.0, 0.0, 900.0) and `hild` street (3893.0, 0.0, 900.0) are 10.00 studs apart | confusing at 14
- `nell` street (3878.0, 0.0, 900.0) and `pip` street (3888.0, 0.0, 900.0) are 10.00 studs apart | confusing at 14
- `pippa` cutting (4136.0, 0.0, 758.0) and `mica` cutting (4146.0, 0.0, 758.0) are 10.00 studs apart | confusing at 14
- `sook` street (3878.0, 0.0, 905.0) and `ria` street (3888.0, 0.0, 905.0) are 10.00 studs apart | confusing at 14
- `tove` cutting (4141.0, 0.0, 758.0) and `tavi` cutting (4151.0, 0.0, 758.0) are 10.00 studs apart | confusing at 14
- `wrenna` street (3868.0, 0.0, 900.0) and `nell` street (3878.0, 0.0, 900.0) are 10.00 studs apart | confusing at 14
- `cass` street (3873.0, 0.0, 900.0) and `letty` street (3883.0, 0.0, 905.0) are 11.18 studs apart | confusing at 14
- `hild` street (3893.0, 0.0, 900.0) and `letty` street (3883.0, 0.0, 905.0) are 11.18 studs apart | confusing at 14
- `lune` plaza (4054.0, 0.0, 798.0) and `peg` plaza (4044.0, 0.0, 803.0) are 11.18 studs apart | confusing at 14
- `mira` street (3883.0, 0.0, 900.0) and `kit` street (3873.0, 0.0, 905.0) are 11.18 studs apart | confusing at 14
- `nell` street (3878.0, 0.0, 900.0) and `mara` street (3868.0, 0.0, 905.0) are 11.18 studs apart | confusing at 14
- `nell` street (3878.0, 0.0, 900.0) and `ria` street (3888.0, 0.0, 905.0) are 11.18 studs apart | confusing at 14
- `pip` street (3888.0, 0.0, 900.0) and `sook` street (3878.0, 0.0, 905.0) are 11.18 studs apart | confusing at 14
- `wrenna` street (3868.0, 0.0, 900.0) and `sook` street (3878.0, 0.0, 905.0) are 11.18 studs apart | confusing at 14
- `bess` plaza (4044.0, 0.0, 798.0) and `greta` plaza (4059.0, 0.0, 798.0) are 15.00 studs apart | below 28
- `cass` street (3873.0, 0.0, 900.0) and `pip` street (3888.0, 0.0, 900.0) are 15.00 studs apart | below 28
- `ivo` plaza (4049.0, 0.0, 798.0) and `anwe` plaza (4064.0, 0.0, 798.0) are 15.00 studs apart | below 28
- `kit` street (3873.0, 0.0, 905.0) and `ria` street (3888.0, 0.0, 905.0) are 15.00 studs apart | below 28
- `lune` plaza (4054.0, 0.0, 798.0) and `coby` plaza (4069.0, 0.0, 798.0) are 15.00 studs apart | below 28
- `mara` street (3868.0, 0.0, 905.0) and `letty` street (3883.0, 0.0, 905.0) are 15.00 studs apart | below 28
- `nell` street (3878.0, 0.0, 900.0) and `hild` street (3893.0, 0.0, 900.0) are 15.00 studs apart | below 28
- `pippa` cutting (4136.0, 0.0, 758.0) and `tavi` cutting (4151.0, 0.0, 758.0) are 15.00 studs apart | below 28
- `tove` cutting (4141.0, 0.0, 758.0) and `june` cutting (4156.0, 0.0, 758.0) are 15.00 studs apart | below 28
- `wrenna` street (3868.0, 0.0, 900.0) and `mira` street (3883.0, 0.0, 900.0) are 15.00 studs apart | below 28
- `cass` street (3873.0, 0.0, 900.0) and `ria` street (3888.0, 0.0, 905.0) are 15.81 studs apart | below 28
- `greta` plaza (4059.0, 0.0, 798.0) and `peg` plaza (4044.0, 0.0, 803.0) are 15.81 studs apart | below 28
- `hild` street (3893.0, 0.0, 900.0) and `sook` street (3878.0, 0.0, 905.0) are 15.81 studs apart | below 28
- `mira` street (3883.0, 0.0, 900.0) and `mara` street (3868.0, 0.0, 905.0) are 15.81 studs apart | below 28
- `pip` street (3888.0, 0.0, 900.0) and `kit` street (3873.0, 0.0, 905.0) are 15.81 studs apart | below 28
- `wrenna` street (3868.0, 0.0, 900.0) and `letty` street (3883.0, 0.0, 905.0) are 15.81 studs apart | below 28
- `orla` tree (4124.0, 23.0, 786.0) and `ode` tree (4140.5, 23.0, 786.0) are 16.50 studs apart | below 28
- `dora` tree (4160.0, 33.6, 779.0) and `ede` tree (4160.0, 40.4, 762.0) are 18.31 studs apart | below 28
- `bess` plaza (4044.0, 0.0, 798.0) and `anwe` plaza (4064.0, 0.0, 798.0) are 20.00 studs apart | below 28
- `cass` street (3873.0, 0.0, 900.0) and `hild` street (3893.0, 0.0, 900.0) are 20.00 studs apart | below 28
- `ivo` plaza (4049.0, 0.0, 798.0) and `coby` plaza (4069.0, 0.0, 798.0) are 20.00 studs apart | below 28
- `mara` street (3868.0, 0.0, 905.0) and `ria` street (3888.0, 0.0, 905.0) are 20.00 studs apart | below 28
- `pippa` cutting (4136.0, 0.0, 758.0) and `june` cutting (4156.0, 0.0, 758.0) are 20.00 studs apart | below 28
- `wrenna` street (3868.0, 0.0, 900.0) and `pip` street (3888.0, 0.0, 900.0) are 20.00 studs apart | below 28
- `anwe` plaza (4064.0, 0.0, 798.0) and `peg` plaza (4044.0, 0.0, 803.0) are 20.62 studs apart | below 28
- `hild` street (3893.0, 0.0, 900.0) and `kit` street (3873.0, 0.0, 905.0) are 20.62 studs apart | below 28
- `pip` street (3888.0, 0.0, 900.0) and `mara` street (3868.0, 0.0, 905.0) are 20.62 studs apart | below 28
- `wrenna` street (3868.0, 0.0, 900.0) and `ria` street (3888.0, 0.0, 905.0) are 20.62 studs apart | below 28
- `ode` tree (4140.5, 23.0, 786.0) and `sera` tree (4160.0, 33.8, 786.0) are 22.29 studs apart | below 28
- `ode` tree (4140.5, 23.0, 786.0) and `dora` tree (4160.0, 33.6, 779.0) are 23.27 studs apart | below 28
- `sera` tree (4160.0, 33.8, 786.0) and `ede` tree (4160.0, 40.4, 762.0) are 24.89 studs apart | below 28
- `bess` plaza (4044.0, 0.0, 798.0) and `coby` plaza (4069.0, 0.0, 798.0) are 25.00 studs apart | below 28
- `wrenna` street (3868.0, 0.0, 900.0) and `hild` street (3893.0, 0.0, 900.0) are 25.00 studs apart | below 28
- `coby` plaza (4069.0, 0.0, 798.0) and `peg` plaza (4044.0, 0.0, 803.0) are 25.50 studs apart | below 28
- `hild` street (3893.0, 0.0, 900.0) and `mara` street (3868.0, 0.0, 905.0) are 25.50 studs apart | below 28

### Additional pairs between 14 and 28 studs (35)
- `bess` plaza (4044.0, 0.0, 798.0) and `greta` plaza (4059.0, 0.0, 798.0) are 15.00 studs apart | below 28
- `cass` street (3873.0, 0.0, 900.0) and `pip` street (3888.0, 0.0, 900.0) are 15.00 studs apart | below 28
- `ivo` plaza (4049.0, 0.0, 798.0) and `anwe` plaza (4064.0, 0.0, 798.0) are 15.00 studs apart | below 28
- `kit` street (3873.0, 0.0, 905.0) and `ria` street (3888.0, 0.0, 905.0) are 15.00 studs apart | below 28
- `lune` plaza (4054.0, 0.0, 798.0) and `coby` plaza (4069.0, 0.0, 798.0) are 15.00 studs apart | below 28
- `mara` street (3868.0, 0.0, 905.0) and `letty` street (3883.0, 0.0, 905.0) are 15.00 studs apart | below 28
- `nell` street (3878.0, 0.0, 900.0) and `hild` street (3893.0, 0.0, 900.0) are 15.00 studs apart | below 28
- `pippa` cutting (4136.0, 0.0, 758.0) and `tavi` cutting (4151.0, 0.0, 758.0) are 15.00 studs apart | below 28
- `tove` cutting (4141.0, 0.0, 758.0) and `june` cutting (4156.0, 0.0, 758.0) are 15.00 studs apart | below 28
- `wrenna` street (3868.0, 0.0, 900.0) and `mira` street (3883.0, 0.0, 900.0) are 15.00 studs apart | below 28
- `cass` street (3873.0, 0.0, 900.0) and `ria` street (3888.0, 0.0, 905.0) are 15.81 studs apart | below 28
- `greta` plaza (4059.0, 0.0, 798.0) and `peg` plaza (4044.0, 0.0, 803.0) are 15.81 studs apart | below 28
- `hild` street (3893.0, 0.0, 900.0) and `sook` street (3878.0, 0.0, 905.0) are 15.81 studs apart | below 28
- `mira` street (3883.0, 0.0, 900.0) and `mara` street (3868.0, 0.0, 905.0) are 15.81 studs apart | below 28
- `pip` street (3888.0, 0.0, 900.0) and `kit` street (3873.0, 0.0, 905.0) are 15.81 studs apart | below 28
- `wrenna` street (3868.0, 0.0, 900.0) and `letty` street (3883.0, 0.0, 905.0) are 15.81 studs apart | below 28
- `orla` tree (4124.0, 23.0, 786.0) and `ode` tree (4140.5, 23.0, 786.0) are 16.50 studs apart | below 28
- `dora` tree (4160.0, 33.6, 779.0) and `ede` tree (4160.0, 40.4, 762.0) are 18.31 studs apart | below 28
- `bess` plaza (4044.0, 0.0, 798.0) and `anwe` plaza (4064.0, 0.0, 798.0) are 20.00 studs apart | below 28
- `cass` street (3873.0, 0.0, 900.0) and `hild` street (3893.0, 0.0, 900.0) are 20.00 studs apart | below 28
- `ivo` plaza (4049.0, 0.0, 798.0) and `coby` plaza (4069.0, 0.0, 798.0) are 20.00 studs apart | below 28
- `mara` street (3868.0, 0.0, 905.0) and `ria` street (3888.0, 0.0, 905.0) are 20.00 studs apart | below 28
- `pippa` cutting (4136.0, 0.0, 758.0) and `june` cutting (4156.0, 0.0, 758.0) are 20.00 studs apart | below 28
- `wrenna` street (3868.0, 0.0, 900.0) and `pip` street (3888.0, 0.0, 900.0) are 20.00 studs apart | below 28
- `anwe` plaza (4064.0, 0.0, 798.0) and `peg` plaza (4044.0, 0.0, 803.0) are 20.62 studs apart | below 28
- `hild` street (3893.0, 0.0, 900.0) and `kit` street (3873.0, 0.0, 905.0) are 20.62 studs apart | below 28
- `pip` street (3888.0, 0.0, 900.0) and `mara` street (3868.0, 0.0, 905.0) are 20.62 studs apart | below 28
- `wrenna` street (3868.0, 0.0, 900.0) and `ria` street (3888.0, 0.0, 905.0) are 20.62 studs apart | below 28
- `ode` tree (4140.5, 23.0, 786.0) and `sera` tree (4160.0, 33.8, 786.0) are 22.29 studs apart | below 28
- `ode` tree (4140.5, 23.0, 786.0) and `dora` tree (4160.0, 33.6, 779.0) are 23.27 studs apart | below 28
- `sera` tree (4160.0, 33.8, 786.0) and `ede` tree (4160.0, 40.4, 762.0) are 24.89 studs apart | below 28
- `bess` plaza (4044.0, 0.0, 798.0) and `coby` plaza (4069.0, 0.0, 798.0) are 25.00 studs apart | below 28
- `wrenna` street (3868.0, 0.0, 900.0) and `hild` street (3893.0, 0.0, 900.0) are 25.00 studs apart | below 28
- `coby` plaza (4069.0, 0.0, 798.0) and `peg` plaza (4044.0, 0.0, 803.0) are 25.50 studs apart | below 28
- `hild` street (3893.0, 0.0, 900.0) and `mara` street (3868.0, 0.0, 905.0) are 25.50 studs apart | below 28

## Target 4 - old save where the girl is already in the party

Target 4 already correct. Check run: old save with `met = { mica = true, anwe = true }`, `party = { anwe, mica }`, `revealed = { anwe = true }` loads through `saved()` with anwe still met and still in the party. Her find is already met so `watchFinds` sets no prompt, `refreshFindPrompt` hides the prompt when `live.met == true`, `takeFind` returns false before meet, and `Cards.meet` returns true early before `awardFirstFind`, save or push. Neither `takeFind` nor `Cards.meet` fires `Reveal`; only `addBond` fires `Reveal` once when bond reaches full and `revealed` is false. So her find shows as met, pays nothing on a tap, and does not open a reveal again.

## Outside-lane notes (reported only)

- `Save.hydrate` still rejects non-table cards; left untouched.
- `HG_TalkOpen` has no writer; left untouched.
- HUD find toast 16 against server 14; server 14 is right, recommendation remains keep server 14 and align HUD to 14. Left untouched.

## Checks and captures

- 20 fail-first rounds in `captures/card-audit-pass66/fail-first.log`.
- One real proof in `captures/card-audit-pass66/real-proof.log`.
- Focused pass 66 rounds: `Ran 20 tests OK`; full card suite: `Ran 1463 tests OK (skipped=34)`; count mirror 10334 (origin 10314 + 20 pass 66 tests).
- Base `12aa81c6b`; fix/tests `d14ffafc1`; fresh origin/main `b9daf3ba8` (pickaxe 102, map 59, NPC 57 work) merged keeping both sides in `b3ed158fd`. 0 Studio Play frames, no Studio writes, no save, no publish.
