# The ore ladder

This file is the contract. Every number here is agreed and running. Any change to it is a board entry, not a quiet edit. If the code disagrees with a line, the code gets fixed to the contract. A line marked `VERIFY` is a number the code does not yet match or does not yet show.

| step | number | source | code |
|---|---|---|---|
| Hit pacing | a hit every 0.4 s while the player keeps swinging. That is the break rhythm. | internal decision, from play | `VERIFY` - no hit interval constant found in `Config.luau` |
| Break state | 3 hits land the break. State 1 on hit 1, state 2 on hit 2, state 3 on hit 3, which is the break face and the drop. | internal decision, from play | matches: `Config` seam `hits = 3` |
| Drop | 4 to 6 shards per seam. | internal decision, from measurement | `VERIFY` - `Config.shardsPerSeam = 10`, so the code pays 10, not 4 to 6 |
| Core | a core appears in 1 seam in 3. | internal decision, from measurement | matches: `Config.coreChance = 1 / 3` |
| Core work | 60 s of work to free a core once it is revealed. | internal decision, from play | `VERIFY` - no 60 s core value found in `Config.luau` |
| CUT | 2 s to cut a core into money. | internal decision, from play | `VERIFY` - `Config.cutHoldSeconds = 0.35`, and its comment says under two by design |
| Reveal | 6 s between the break face showing and the drop settling. | internal decision, from play | `VERIFY` - no 6 s reveal value found in `Config.luau` |
| Reset | a node returns to state 0 for the next player, and the core is saved the moment it is cut. | internal decision, from play | `VERIFY` - no reset-to-state-0 value found in `Config.luau`; the save-on-cut rule stands |

The shard counts are `from measurement`. The pacing is `from play`. Both were settled before this file existed, on the board and in `WORK-QUEUE-PARTNER.md`.

The interface: one attribute, `DamageStage`, 0 to 3, on a node. Nothing else is shared with a builder.
