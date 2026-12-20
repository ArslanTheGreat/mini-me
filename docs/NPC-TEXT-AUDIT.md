# NPC Text Audit - Pass 70

Base: NPC Audit Pass 69 (`cc533e6b7`). Mode: TEST ONLY, 0 Studio Play frames, no Studio writes, no save, no publish. Read-only HUD files untouched and hash guard stays 26 hashes for 13 names. `Pickaxe.luau`, `Tools.luau`, `PickaxeJuice.luau`, movement and mine files untouched.

Every line here is collected from the real Luau source, not from a doc. Rebuild this report with `python3 scripts/test/npc_text_audit.py --write`.

## Inventory from real code

| Category | Count | Source |
|---|---:|---|
| greetings | 57 | `TownFolk.luau` FOLK (9 x 3), `NpcTalk.luau` role fallbacks (9 x 3) and DEFAULT (3) |
| hints | 51 | `Guidance.luau` STEPS, NPC hints, field work, prompts and toasts; read-only `GuidanceHud.luau` lines |
| refusal | 8 | `DeepWellClient.luau` refusals, `Guidance.luau` active-quest toast, `Shop.luau` and `Outfitters.luau` shop replies |
| deep well lines | 39 | `DeepWell.luau` GIRLS dialogue and sign; `DeepWellClient.luau` screen labels and templates |
| away and return | 2 | `DeepWellClient.luau` once-only ready callout |
| name cap | 12 | `NpcTalk.luau` NAMES and prompt; `TalkBox.luau` fallback and More button |
| error-ish | 16 | `DeepWell.luau` refusal reasons; `DiverIntro.luau` replies |
| **All lines collected** | **185** | **176 unique text values** |

Console print tags are developer lines, not NPC lines: `[DeepWell]`, `[FirstDescent]`, `[Folk]`, `[Guide]`, `[Shop]`.

## Problem class: Spelling

| Check | Result | Detail |
|---|---|---|
| Spelling in all 185 collected lines | PASS | 0 faults; checker flags `recieve` and `teh`. |
| Checker catches typos | PASS | `spelling_faults(["recieve the grain", "teh well"])` flags both. |

## Problem class: Placeholder or debug word

| Check | Result | Detail |
|---|---|---|
| Debug words, placeholders, raw format markers or nil markers | PASS | 0 faults. Runtime formats are rendered before they reach this list. |
| Checker catches placeholders | PASS | `placeholder_faults(["TODO seam", "%s shards", "nil"])` flags all three. |

## Problem class: Same line twice, missing thing and prompt words

| Check | Result | Detail |
|---|---|---|
| Same line twice inside one dialog | PASS | 0 faults across TownFolk, NpcTalk and DeepWell girl lists. |
| Line names something absent, removed, or the wrong action/role | PASS | 0 open; plain fixes listed below. No line says removed currency Glimmer. |
| Guidance hint names the live prompt word | PASS | 0 open; Mine, Take core, Cut core and Summon match the live prompts. |

## Problem class: 320 px fit

Measure: conservative BuilderSans estimate from `card_pass45_pin.text_width` (narrow 3.1, wide 8.8, upper 7.0, space/dash 3.4, other 5.6 at 12 px, x1.06 bold). Phone screen 320 px wide; talk box 296 px wide; rows 272 px and the third row 234 px. TalkBox rows use `TextScaled` with max 16 px.

| Fit check | Result | Detail |
|---|---|---|
| Dialogue rows measured | PASS | 63 rows; longest 45 characters; 0 over `MAX_LINE = 46`. |
| Widest line at 16 px | PASS | `The Cutting House opens early. I queue early.` is 316.2 px; third row 234 px scales to 11.84 px, no clip. |
| Single-line rows that clip | PASS | 0 clipped; TextScaled keeps each row inside its 20 px height. |

## Problem class: Name cap

| Check | Result | Detail |
|---|---|---|
| 18 character cap | PASS | `MAX_NAME = 18` in TalkBox; longest collected name 8; 0 over cap. |
| Fallback and long example | PASS | missing name falls back to `Villager`; a long name becomes 15 letters + `...` = 18 characters. |

## Problem class: Timing and repeats on a phone

| Check | Result | Detail |
|---|---|---|
| Same hint twice in a row | PASS | `Guidance.queueHint` skips a hint already showing or already queued; a burst A, B, B shows A then B once. |
| Refusal line repeats every press | PASS | `Guidance.accept` sends `Quest already active: ...` once per step, not on every G press. |
| Once-only ready line replays after rejoin | PASS | `DeepWell.load` sets `lastDust` to the current wallet before `push`, so `THE DEEP WELL IS READY` does not replay when a player rejoins already able to pull. |

## Problem class: Read-only, copies and protected files

| Check | Result | Detail |
|---|---|---|
| BETA and map copies | PASS | 8/8 pairs byte-identical. |
| Read-only HUD files | PASS | `GuidanceHud.luau` was read for the audit and not edited; hash guard stays 26 hashes for 13 names. |
| Protected files | PASS | `Pickaxe.luau`, `Tools.luau` and `PickaxeJuice.luau` untouched. |

## Fixes done in lane

| # | File | Plain fault | Fix |
|---|---|---|---|
| 1 | `Guidance.luau` (both copies) | `first_seam` line said Swing; live prompt is Mine. | Line is `Mine the glowing rock three times.` |
| 2 | `Guidance.luau` (both copies) | `take_core` line said TAKE; live prompt is Take core. | Line is `Tap Take core on the floating core.` |
| 3 | `Guidance.luau` (both copies) | `cut_core` line said CUT; live prompt is Cut core. | Line is `Hold Cut core at the town bench.` |
| 4 | `Guidance.luau` (both copies) | `first_girl` line said Make a pull; live prompt is Summon. | Line is `Press Summon at the Deep Well in town.` |
| 5 | `TownFolk.luau` (both copies) | Sedge said `Lumen opens the Deep Well.`, but the live pull costs Shards and Lumen is only paid after a pull. | Line is `Shards open the Deep Well.` |
| 6 | `Guidance.luau` (both copies) | A queued hint could repeat the same text twice in a row. | `queueHint` skips a hint already showing or already queued. |
| 7 | `Guidance.luau` (both copies) | `Quest already active: ...` fired on every press of the quest prompt. | One `acceptNudge` guard per step; repeated press is silent until the step changes. |
| 8 | `DeepWell.luau` (both copies) | `THE DEEP WELL IS READY` replayed on every rejoin because load started with no `lastDust`. | Load sets `p.lastDust = walletShards(player)` before `push`, so only a real crossing shows the line. |
| 9 | `DeepWellClient.luau` (both copies) | Default girl role label said `MINER` while Mica Vale's live role is `CUTTER` and Roster says cutter. | Default label is `CUTTER`. |
| 10 | `DeepWellClient.luau` (both copies) | Default duplicate label had one space; live value uses two spaces (`DUPLICATE  +25 SHARDS`). | Default label matches the live two-space value. |

## Taste calls for Arslan

| Label | Line | Question | Recommendation |
|---|---|---|---|
| TEXT-NPC-1 | Bram: `Cut your cores at the bench. I take the rest.` | The Cutting House pays the player; Bram says he takes the rest. | **Keep** as town flavour, or rewrite to `Cut your cores at the bench. It pays fair.` |
| TEXT-NPC-2 | Read-only `GuidanceHud` GUIDE_LINES and default card line | They still say Swing, `E cuts`, `Q takes` and `Walk up and swing` while live prompts are Mine, Take core, Cut core and Summon. | **Update** these read-only HUD strings through Boofy or with owner approval; no read-only HUD file was touched here. |
| TEXT-NPC-3 | `click to skip`, `click to close` against uppercase Deep Well buttons | Mixed lowercase hint style and uppercase button style. | **Keep** lowercase hints; they are common phone hint text and fit. |
| TEXT-NPC-4 | `PULL x10   450` in the Deep Well | The bulk button omits the currency word. | **Keep** as is; `COST 50 PER PULL` and the Shards balance sit above it. |

## Every collected line

| # | Category | Group | Speaker/step | Kind | Line | Chars |
|---:|---|---|---|---|---|---:|
| 1 | greetings | TownFolk | Marlow | line 1 | `Tools, lanterns and a fair price in Shards.` | 43 |
| 2 | greetings | TownFolk | Marlow | line 2 | `Bring EXP. I do not bite.` | 25 |
| 3 | greetings | TownFolk | Marlow | line 3 | `A lantern kept dry outlasts the dark.` | 37 |
| 4 | greetings | TownFolk | Ida | line 1 | `The Cutting House opens early. I queue early.` | 45 |
| 5 | greetings | TownFolk | Ida | line 2 | `The board is slow today, I fear.` | 32 |
| 6 | greetings | TownFolk | Ida | line 3 | `Patience is a miner's first tool.` | 33 |
| 7 | greetings | TownFolk | Nell | line 1 | `One lantern and a handful of EXP.` | 33 |
| 8 | greetings | TownFolk | Nell | line 2 | `The dark is not so bad with light.` | 34 |
| 9 | greetings | TownFolk | Nell | line 3 | `I keep the EXP close to my sleeve.` | 34 |
| 10 | greetings | TownFolk | Sedge | line 1 | `Shards open the Deep Well.` | 26 |
| 11 | greetings | TownFolk | Sedge | line 2 | `Girls come out and stand beside you.` | 36 |
| 12 | greetings | TownFolk | Sedge | line 3 | `One Summon is all it takes to wake them.` | 40 |
| 13 | greetings | TownFolk | Bram | line 1 | `Cut your cores at the bench. I take the rest.` | 45 |
| 14 | greetings | TownFolk | Bram | line 2 | `Good steel remembers the hand.` | 30 |
| 15 | greetings | TownFolk | Bram | line 3 | `Bring a core. I will tell you its worth.` | 40 |
| 16 | greetings | TownFolk | Toby | line 1 | `Fine day in Wellmouth. Dry, for once.` | 37 |
| 17 | greetings | TownFolk | Toby | line 2 | `Walk the ring with me if you like.` | 34 |
| 18 | greetings | TownFolk | Toby | line 3 | `The ring keeps the town honest.` | 31 |
| 19 | greetings | TownFolk | Rowe | line 1 | `The falls are loud over Wellmouth today.` | 40 |
| 20 | greetings | TownFolk | Rowe | line 2 | `You hear them in the seams below.` | 33 |
| 21 | greetings | TownFolk | Rowe | line 3 | `I walk where the spray cannot reach.` | 36 |
| 22 | greetings | TownFolk | Pip | line 1 | `I keep this Wellmouth street clean. Me.` | 39 |
| 23 | greetings | TownFolk | Pip | line 2 | `Mind the boots. I just swept.` | 29 |
| 24 | greetings | TownFolk | Pip | line 3 | `Dust in the seams hides a good shine.` | 37 |
| 25 | greetings | TownFolk | Ottilie | line 1 | `Good spot to watch the Deep Well.` | 33 |
| 26 | greetings | TownFolk | Ottilie | line 2 | `The stones are warm. Sit if you like.` | 37 |
| 27 | greetings | TownFolk | Ottilie | line 3 | `The Deep Well can wait until dusk.` | 34 |
| 28 | greetings | NpcTalk role fallback | LINES | line 1 | `Iron wants a slow hand.` | 23 |
| 29 | greetings | NpcTalk role fallback | LINES | line 2 | `Rush and you lose the edge.` | 27 |
| 30 | greetings | NpcTalk role fallback | LINES | line 3 | `Bring me a core and I will show you.` | 36 |
| 31 | greetings | NpcTalk role fallback | shopkeeper | line 1 | `Good gear costs good Shards.` | 28 |
| 32 | greetings | NpcTalk role fallback | shopkeeper | line 2 | `Bring EXP and we will talk.` | 27 |
| 33 | greetings | NpcTalk role fallback | shopkeeper | line 3 | `Shards first. Then the good gear.` | 33 |
| 34 | greetings | NpcTalk role fallback | queue | line 1 | `We wait our turn.` | 17 |
| 35 | greetings | NpcTalk role fallback | queue | line 2 | `The board calls us when it is ready.` | 36 |
| 36 | greetings | NpcTalk role fallback | queue | line 3 | `No one jumps the line in Wellmouth.` | 35 |
| 37 | greetings | NpcTalk role fallback | well_keeper | line 1 | `The well is deep.` | 17 |
| 38 | greetings | NpcTalk role fallback | well_keeper | line 2 | `The water is cold. Do not lean too far.` | 39 |
| 39 | greetings | NpcTalk role fallback | well_keeper | line 3 | `Shards open the well. Lumen is its gift.` | 40 |
| 40 | greetings | NpcTalk role fallback | sweeper | line 1 | `Dust everywhere.` | 16 |
| 41 | greetings | NpcTalk role fallback | sweeper | line 2 | `It hides the shine in the seams.` | 32 |
| 42 | greetings | NpcTalk role fallback | sweeper | line 3 | `Somebody must keep it clean.` | 28 |
| 43 | greetings | NpcTalk role fallback | sitter | line 1 | `Sit a while.` | 12 |
| 44 | greetings | NpcTalk role fallback | sitter | line 2 | `The sun on these stones is worth it.` | 36 |
| 45 | greetings | NpcTalk role fallback | sitter | line 3 | `The Deep Well can wait.` | 23 |
| 46 | greetings | NpcTalk role fallback | walker | line 1 | `I walk the ring twice a day.` | 28 |
| 47 | greetings | NpcTalk role fallback | walker | line 2 | `It keeps my knees honest.` | 25 |
| 48 | greetings | NpcTalk role fallback | walker | line 3 | `The ring is the heart of Wellmouth.` | 35 |
| 49 | greetings | NpcTalk role fallback | miner | line 1 | `Every seam has a grain.` | 23 |
| 50 | greetings | NpcTalk role fallback | miner | line 2 | `Find it and the core comes free.` | 32 |
| 51 | greetings | NpcTalk role fallback | miner | line 3 | `The dark ones fight back.` | 25 |
| 52 | greetings | NpcTalk role fallback | fighter | line 1 | `Guard your back in the dark.` | 28 |
| 53 | greetings | NpcTalk role fallback | fighter | line 2 | `The bats do not ask first.` | 26 |
| 54 | greetings | NpcTalk role fallback | fighter | line 3 | `Nothing climbs past me without a word.` | 38 |
| 55 | greetings | NpcTalk default | Villager | line 1 | `Morning.` | 8 |
| 56 | greetings | NpcTalk default | Villager | line 2 | `Mind the seams on the way down.` | 31 |
| 57 | greetings | NpcTalk default | Villager | line 3 | `The well keeps its own counsel.` | 31 |
| 58 | name cap | NpcTalk.NAMES | shopkeeper | speaker header | `Marlow` | 6 |
| 59 | name cap | NpcTalk.NAMES | queue_one | speaker header | `Ida` | 3 |
| 60 | name cap | NpcTalk.NAMES | queue_two | speaker header | `Nell` | 4 |
| 61 | name cap | NpcTalk.NAMES | well_keeper | speaker header | `Sedge` | 5 |
| 62 | name cap | NpcTalk.NAMES | smith | speaker header | `Bram` | 4 |
| 63 | name cap | NpcTalk.NAMES | walker_one | speaker header | `Toby` | 4 |
| 64 | name cap | NpcTalk.NAMES | walker_two | speaker header | `Rowe` | 4 |
| 65 | name cap | NpcTalk.NAMES | sweeper | speaker header | `Pip` | 3 |
| 66 | name cap | NpcTalk.NAMES | sitter | speaker header | `Ottilie` | 7 |
| 67 | name cap | Talk prompt | prompt | prompt label | `Villager` | 8 |
| 68 | name cap | TalkBox fallback | fallback | speaker fallback | `Villager` | 8 |
| 69 | name cap | TalkBox More | More | page/close button | `…` | 1 |
| 70 | hints | Guidance step | first_seam | step title | `BREAK THE GLOWING ROCK` | 22 |
| 71 | hints | Guidance step | first_seam | step line | `Mine the glowing rock three times.` | 34 |
| 72 | hints | Guidance step | first_seam | step where | `THE GLOWING ROCK` | 16 |
| 73 | hints | Guidance reward chip | first_seam | reward chip | `+250 Shards +20 EXP` | 19 |
| 74 | hints | Guidance step | take_core | step title | `TAKE THE CORE` | 13 |
| 75 | hints | Guidance step | take_core | step line | `Tap Take core on the floating core.` | 35 |
| 76 | hints | Guidance step | take_core | step where | `THE CORE` | 8 |
| 77 | hints | Guidance reward chip | take_core | reward chip | `+1 core` | 7 |
| 78 | hints | Guidance step | cut_core | step title | `CUT THE CORE` | 12 |
| 79 | hints | Guidance step | cut_core | step line | `Hold Cut core at the town bench.` | 32 |
| 80 | hints | Guidance step | cut_core | step where | `THE CUTTING BENCH` | 17 |
| 81 | hints | Guidance reward chip | cut_core | reward chip | `+12 Shards` | 10 |
| 82 | hints | Guidance step | buy_pick | step title | `BUY THE STONE PICKAXE` | 21 |
| 83 | hints | Guidance step | buy_pick | step line | `Buy the Stone Pickaxe in SHOP for 250 Shards + 20 EXP.` | 54 |
| 84 | hints | Guidance step | buy_pick | step where | `THE SHOP` | 8 |
| 85 | hints | Guidance reward chip | buy_pick | reward chip | `+80 Shards +10 EXP` | 18 |
| 86 | hints | Guidance step | five_seams | step title | `BREAK FIVE ORE SEAMS` | 20 |
| 87 | hints | Guidance step | five_seams | step line | `Break five ore seams on the map with it.` | 40 |
| 88 | hints | Guidance step | five_seams | step where | `THE NEAREST ORE` | 15 |
| 89 | hints | Guidance reward chip | five_seams | reward chip | `+60 Shards +15 EXP` | 18 |
| 90 | hints | Guidance step | first_girl | step title | `VISIT THE DEEP WELL` | 19 |
| 91 | hints | Guidance step | first_girl | step line | `Press Summon at the Deep Well in town.` | 38 |
| 92 | hints | Guidance step | first_girl | step where | `THE DEEP WELL` | 13 |
| 93 | hints | Guidance reward chip | first_girl | reward chip | `+100 Shards +20 EXP` | 19 |
| 94 | hints | Guidance NPC hint | first_seam | hint line | `Talk to Bram at THE FORGE.` | 26 |
| 95 | hints | Guidance NPC hint | take_core | hint line | `Talk to Sedge at THE PLAZA WELL.` | 32 |
| 96 | hints | Guidance NPC hint | cut_core | hint line | `Talk to Marlow at THE SHOP.` | 27 |
| 97 | hints | Guidance NPC hint | buy_pick | hint line | `Talk to Marlow at THE SHOP.` | 27 |
| 98 | hints | Guidance NPC hint | five_seams | hint line | `Talk to Bram at THE FORGE.` | 26 |
| 99 | hints | Guidance NPC hint | first_girl | hint line | `Talk to Sedge at THE PLAZA WELL.` | 32 |
| 100 | hints | Guidance field work | seams | daily title | `BREAK 20 SEAMS` | 14 |
| 101 | hints | Guidance field work | beasts | daily title | `DEFEAT 3 CREATURES` | 18 |
| 102 | hints | Guidance field work | sweep | daily title | `FELL A WHOLE ORE NODE` | 21 |
| 103 | hints | Guidance feed | Guidance | feed line | `FIELD WORK IS OPEN` | 18 |
| 104 | hints | Guidance feed | Guidance | feed line | `Three tasks, each with its own timer.` | 37 |
| 105 | hints | Guidance feed | Guidance | feed line | `chain done` | 10 |
| 106 | hints | Guidance prompt | quest giver | prompt action | `Quest active` | 12 |
| 107 | hints | Guidance prompt | quest giver | prompt action | `Accept quest` | 12 |
| 108 | hints | Guidance accepted toast | first_seam | toast line | `Quest accepted: BREAK THE GLOWING ROCK` | 38 |
| 109 | hints | Guidance accepted toast | take_core | toast line | `Quest accepted: TAKE THE CORE` | 29 |
| 110 | hints | Guidance accepted toast | cut_core | toast line | `Quest accepted: CUT THE CORE` | 28 |
| 111 | hints | Guidance accepted toast | buy_pick | toast line | `Quest accepted: BUY THE STONE PICKAXE` | 37 |
| 112 | hints | Guidance accepted toast | five_seams | toast line | `Quest accepted: BREAK FIVE ORE SEAMS` | 36 |
| 113 | hints | Guidance accepted toast | first_girl | toast line | `Quest accepted: VISIT THE DEEP WELL` | 35 |
| 114 | hints | GuidanceHud field guide (read-only) | guide 1 | field guide line | `1. Swing at a seam three times to break it.` | 43 |
| 115 | hints | GuidanceHud field guide (read-only) | guide 2 | field guide line | `2. A revealed core: E cuts it for Shards, Q takes it whole.` | 59 |
| 116 | hints | GuidanceHud field guide (read-only) | guide 3 | field guide line | `3. The bench at the town centre cuts a core you carry.` | 54 |
| 117 | hints | GuidanceHud field guide (read-only) | guide 4 | field guide line | `4. Tools: BAG then TOOLS, or tap the tool in the row.` | 53 |
| 118 | hints | GuidanceHud field guide (read-only) | guide 5 | field guide line | `5. Cards come from bond. Cut, and the chip shows who is close.` | 62 |
| 119 | hints | GuidanceHud card default (read-only) | GuideHud | default quest title | `BREAK YOUR FIRST SEAM` | 21 |
| 120 | hints | GuidanceHud card default (read-only) | GuideHud | default quest line | `A seam glows close to the spawn. Walk up and swing.` | 51 |
| 121 | deep well lines | DeepWell girl dialogue | Mica Vale | CUTTER line 1 | `Works the seams. Each break pays Shards.` | 40 |
| 122 | deep well lines | DeepWell girl dialogue | Mica Vale | CUTTER line 2 | `Bring me a lantern. I will find the grain.` | 42 |
| 123 | deep well lines | DeepWell girl dialogue | Mica Vale | CUTTER line 3 | `The dark seams pay the best.` | 28 |
| 124 | deep well lines | DeepWell girl dialogue | Pippa Posy | GUARD line 1 | `Guards the Deep Well. No blade drawn yet.` | 41 |
| 125 | deep well lines | DeepWell girl dialogue | Pippa Posy | GUARD line 2 | `Stand behind me when the dark bites.` | 36 |
| 126 | deep well lines | DeepWell girl dialogue | Pippa Posy | GUARD line 3 | `Nothing climbs past me without a word.` | 38 |
| 127 | error-ish | DeepWell reason | DeepWell | server refusal reason | `pull failed` | 11 |
| 128 | error-ish | DeepWell reason | DeepWell | server refusal reason | `bad player` | 10 |
| 129 | error-ish | DeepWell reason | DeepWell | server refusal reason | `no profile` | 10 |
| 130 | error-ish | DeepWell reason | DeepWell | server refusal reason | `not enough shards` | 17 |
| 131 | error-ish | DeepWell reason | DeepWell | server refusal reason | `wallet refused` | 14 |
| 132 | error-ish | DeepWell reason | DeepWell | server refusal reason | `bulk size is ten` | 16 |
| 133 | error-ish | DeepWell reason | DeepWell | server refusal reason | `bad request` | 11 |
| 134 | error-ish | DeepWell reason | DeepWell | server refusal reason | `busy` | 4 |
| 135 | error-ish | DeepWell reason | DeepWell | server refusal reason | `cooldown` | 8 |
| 136 | deep well lines | DeepWellClient screen | Deep Well | shard chip default | `0 SHARDS` | 8 |
| 137 | deep well lines | DeepWellClient screen | Deep Well | screen title | `DEEP WELL` | 9 |
| 138 | deep well lines | DeepWellClient screen | Deep Well | screen subtitle | `SUMMON THE GIRLS OF THE WELL` | 28 |
| 139 | deep well lines | DeepWellClient screen | Deep Well | balance default | `SHARDS 0` | 8 |
| 140 | deep well lines | DeepWellClient screen | Deep Well | cost default | `COST 50 PER PULL` | 16 |
| 141 | deep well lines | DeepWellClient screen | Deep Well | odds row | `C 60%   B 28%   A 9%   S 2.5%   SS 0.5%` | 39 |
| 142 | deep well lines | DeepWellClient screen | Deep Well | pity default | `PITY  0/40 A+    0/200 S+` | 25 |
| 143 | deep well lines | DeepWellClient screen | Deep Well | disabled button suffix | `  COMING SOON` | 13 |
| 144 | deep well lines | DeepWellClient screen | Deep Well | collection tab | `COLLECTION` | 10 |
| 145 | deep well lines | DeepWellClient screen | Deep Well | collection empty | `Collection: empty` | 17 |
| 146 | deep well lines | DeepWellClient screen | Deep Well | rank placeholder | `A` | 1 |
| 147 | deep well lines | DeepWellClient screen | Deep Well | duplicate default | `DUPLICATE  +25 SHARDS` | 21 |
| 148 | deep well lines | DeepWellClient screen | Deep Well | girl name default | `Mica Vale` | 9 |
| 149 | deep well lines | DeepWellClient screen | Deep Well | role default | `CUTTER` | 6 |
| 150 | deep well lines | DeepWellClient screen | Deep Well | gear button | `GEAR` | 4 |
| 151 | deep well lines | DeepWellClient screen | Deep Well | reveal hint | `click to skip` | 13 |
| 152 | deep well lines | DeepWellClient screen | Deep Well | pull loading text | `...` | 3 |
| 153 | deep well lines | DeepWellClient screen | Deep Well | single pull button | `PULL x1` | 7 |
| 154 | deep well lines | DeepWellClient screen | Deep Well | ten pull button | `PULL x10   450` | 14 |
| 155 | deep well lines | DeepWellClient screen | Deep Well | summary title | `TEN PULLS` | 9 |
| 156 | deep well lines | DeepWellClient screen | Deep Well | summary hint | `click to close` | 14 |
| 157 | deep well lines | DeepWellClient screen | Deep Well | new card label | `NEW` | 3 |
| 158 | deep well lines | DeepWellClient screen | Deep Well | shard chip value | `50 SHARDS` | 9 |
| 159 | deep well lines | DeepWellClient screen | Deep Well | balance value | `SHARDS 50` | 9 |
| 160 | deep well lines | DeepWellClient screen | Deep Well | pity value | `PITY  0/40 A+    0/200 S+` | 25 |
| 161 | deep well lines | DeepWellClient screen | Deep Well | collection row | `MINER x1` | 8 |
| 162 | deep well lines | DeepWellClient screen | Deep Well | duplicate value | `DUPLICATE  +25 SHARDS` | 21 |
| 163 | deep well lines | DeepWellClient screen | Deep Well | reveal footer | `rank C   \|   pity 0/40   \|   0/200   \|   click to skip` | 54 |
| 164 | deep well lines | DeepWellClient screen | Deep Well | summary row | ` 1.  C   Mica Vale   NEW` | 24 |
| 165 | deep well lines | DeepWellClient screen | Deep Well | summary footer | `cost 450   Shards 0   pity 0/40   0/200` | 39 |
| 166 | deep well lines | DeepWellClient screen | Deep Well | collection row joined | `Collection: MINER x1` | 20 |
| 167 | deep well lines | DeepWellClient screen | Deep Well | summary best | `best rank C` | 11 |
| 168 | deep well lines | DeepWell world sign | Deep Well | portal sign | `DEEP WELL` | 9 |
| 169 | refusal | DeepWellClient refusal | Deep Well | single pull refusal | `NEED 50 SHARDS  (0)` | 19 |
| 170 | refusal | DeepWellClient refusal | Deep Well | ten pull refusal | `NEED 450 SHARDS  (0)` | 20 |
| 171 | refusal | DeepWellClient refusal | Deep Well | bad reply retry | `Try again in a moment` | 21 |
| 172 | refusal | Guidance refusal | Guidance | active quest toast | `Quest already active: BREAK THE GLOWING ROCK` | 44 |
| 173 | refusal | Shop refusal | Marlow | shop reply | `Try again in a moment` | 21 |
| 174 | refusal | Shop refusal | Marlow | shop reply | `Not enough Shards and EXP` | 25 |
| 175 | refusal | Shop refusal | Marlow | shop reply | `Not enough Shards` | 17 |
| 176 | refusal | Shop refusal | Marlow | shop reply | `Not enough EXP` | 14 |
| 177 | away and return | DeepWell ready callout | Deep Well | ready default | `THE DEEP WELL IS READY` | 22 |
| 178 | away and return | DeepWell ready callout | Deep Well | ready value | `THE DEEP WELL IS READY - 50 SHARDS` | 34 |
| 179 | error-ish | DiverIntro reply | First descent | response line | `Rejoin to load your progress.` | 29 |
| 180 | error-ish | DiverIntro reply | First descent | response line | `The wheel is resting. Try again.` | 32 |
| 181 | error-ish | DiverIntro reply | First descent | response line | `Display pass required.` | 22 |
| 182 | error-ish | DiverIntro reply | First descent | response line | `Choose an owned Gem-Kin.` | 24 |
| 183 | error-ish | DiverIntro reply | First descent | response line | `That action is unavailable.` | 27 |
| 184 | error-ish | DiverIntro reply | First descent | response line | `Try again in a moment.` | 22 |
| 185 | error-ish | DiverIntro reply | First descent | response line | `Please try again.` | 17 |

TEST ONLY, 0 Studio Play frames, no Studio writes, no save, no publish.
