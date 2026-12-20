# NPC audit pass 57 - TEST ONLY

Base fresh origin: `aec4891d8`. Fix/tests: `550bf864d`.
Mode: TEST ONLY, 0 Studio Play frames, no Studio writes, no save and no publish.

## Scope (four targets)

1. **TalkBox / card page - NPC prompt while the card page is open.** `TalkBox.luau` now runs a talk prompt gate even when the talk box is closed. While `panelOpen` is true (including the `GirlCards` Collection page and Card detail), `HG_TalkPrompt` and cast `TalkPrompt` are disabled and recorded in `heldTalkPrompts`. A prompt that fires `PromptShown` while the page is open is held at once. When the page closes, held prompts still in `workspace` are enabled again so they show normally; a destroyed or out-of-range prompt is dropped without a stuck entry. This is the other direction from the card lane closing TalkBox when the page opens.
2. **TalkBox / truth find and NPC prompt - same E key press.** `TalkBox.luau` also listens to `ProximityPromptService.PromptShown` and `PromptHidden` for non-talk prompts on `E`. While such a prompt is shown, talk prompts are held; when it hides, talk prompts are restored. Only one opens on the press, the other does not fire on the same press, and the NPC prompt stays available afterwards. Checked `FindTruth.luau`: it has no `ProximityPrompt` or key handler, so the find plinth itself needed no edit; the shared key gate lives in TalkBox for any same-key prompt.
3. **Guidance hints - two hints at one moment.** `Guidance.luau` now queues nonempty `Q_NpcHint` values with `queueHint`/`flushHint`: the first shows now, the next shows after a 3 second gap, duplicates are skipped and a clear cancels pending hints with a token. `GuidanceHud.luau` adds one `HintBanner` with a serialized queue: one hint shows for 2.6 seconds, then the next shows. No overlap and no dropped hint. Existing Guidance `Q_NpcHint` empty-clear lines remain intact.
4. **People / TownFolk - look-at behind a wall or stall.** `People.luau` adds `facingBlocked`, a raycast from the walker toward the player that excludes the walker model, root and all player characters. `turnBody` turns toward the player only when the line is clear. On a wall or stall hit it skips the player look target and uses the existing home facing branch, so the NPC settles back to its own facing. TownFolk walkers inherit this through `People.walkLoop`; TownFolk copies stay byte-identical.

## Rounds (20, fail-first)

| round | area | fix | proof |
| --- | --- | --- | --- |
| 01 | TalkBox gates talk prompts while a panel is open | TalkBox refreshes a talk prompt gate from panelOpen every Heartbeat even when the talk box is closed, and disables held talk prompts. | `captures/npc-audit-pass57/round-01/` TEST ONLY |
| 02 | TalkBox PromptShown defers a talk prompt during card page | PromptShown holds a talk prompt immediately while the gate is blocked. | `captures/npc-audit-pass57/round-02/` TEST ONLY |
| 03 | TalkBox restores deferred talk prompt after page closes | Gate restores held prompts still in workspace when page and same-key prompts clear. | `captures/npc-audit-pass57/round-03/` TEST ONLY |
| 04 | TalkBox drops destroyed deferred prompt without stuck state | Restore loop checks Parent, IsA ProximityPrompt and IsDescendantOf workspace before enabling. | `captures/npc-audit-pass57/round-04/` TEST ONLY |
| 05 | TalkBox panelOpen includes the GirlCards collection and detail page | panelOpen already detects GirlCards Collection and Card detail; gate now uses it. | `captures/npc-audit-pass57/round-05/` TEST ONLY |
| 06 | TalkBox tracks another prompt that wants the same E key | sharesTalkKey tracks non-talk prompts on E and holds talk prompts while one is shown. | `captures/npc-audit-pass57/round-06/` TEST ONLY |
| 07 | TalkBox restores talk prompt when same-key prompt hides | PromptHidden removes the other prompt and re-enables held talk prompts when clear. | `captures/npc-audit-pass57/round-07/` TEST ONLY |
| 08 | TalkBox scan holds all talk prompt names and avoids duplicates | holdTalkPrompt disables only Enabled prompts once and records them in heldTalkPrompts. | `captures/npc-audit-pass57/round-08/` TEST ONLY |
| 09 | TalkBox and prompt gate copies match | Both TalkBox copies match with the pass 57 gate. | `captures/npc-audit-pass57/round-09/` TEST ONLY |
| 10 | Guidance server queue shows first hint now | flushHint shows the first hint immediately and sets a paced task. | `captures/npc-audit-pass57/round-10/` TEST ONLY |
| 11 | Guidance server queue shows the second hint next after gap | task.delay after 3 seconds clears busy and flushes the next queued hint. | `captures/npc-audit-pass57/round-11/` TEST ONLY |
| 12 | Guidance server queue cancels clear and drops duplicates safely | dropHintQueue cancels pending state and bumps token; duplicate busy text is skipped. | `captures/npc-audit-pass57/round-12/` TEST ONLY |
| 13 | GuidanceHud shows one hint banner at a time with a queue | Added one HintBanner label and a string queue with a single busy flag. | `captures/npc-audit-pass57/round-13/` TEST ONLY |
| 14 | GuidanceHud listens to Q_NpcHint changes and enqueues | AttributeChangedSignal appends distinct nonempty hint text and starts the next show. | `captures/npc-audit-pass57/round-14/` TEST ONLY |
| 15 | GuidanceHud queues next after hint timer with no overlap | Timer token hides banner, clears busy and calls showNextHint. | `captures/npc-audit-pass57/round-15/` TEST ONLY |
| 16 | People facingBlocked ray excludes walker and all player characters | facingBlocked uses RaycastParams Exclude with walker model, root and all player characters. | `captures/npc-audit-pass57/round-16/` TEST ONLY |
| 17 | People turnBody skips look-at through a wall or stall and falls back to home | turnBody adds not facingBlocked; blocked look falls through to the home facing branch. | `captures/npc-audit-pass57/round-17/` TEST ONLY |
| 18 | People facing ray keeps clear line turning and blocks hits | Raycast nil means clear, any hit means blocked; errors settle toward home. | `captures/npc-audit-pass57/round-18/` TEST ONLY |
| 19 | People facing ray guards bad vectors and raycast errors | Vector finite guard, short direction guard and pcall wrapper around raycast. | `captures/npc-audit-pass57/round-19/` TEST ONLY |
| 20 | TownFolk and Guidance copies keep pass 57 fixes | TownFolk uses People.walkLoop; TownFolk, TalkBox, People, Guidance and GuidanceHud pairs are byte-identical. | `captures/npc-audit-pass57/round-20/` TEST ONLY |

## Checks

- Fail-first against pre-fix HEAD `aec4891d8`: `Ran 20 tests FAILED (failures=20)`.
- Focused pass 57 on edited tree: `Ran 20 tests OK`.
- All NPC suite: `Ran 1152 tests OK (skipped=172)`.
- BETA/map byte-identical: `TalkBox.luau`, `Guidance.luau`, `GuidanceHud.luau`, `People.luau`, `TownFolk.luau`.
- No old pins needed a refresh.
- 20 `npc pass 57` TEST ONLY rows in `docs/PROOF-LEDGER.md`; `python3 scripts/proof_ledger.py --check` clean; `python3 scripts/queue_check.py` -> `QUEUE OK`.
- No Luau binary on this VM, so runtime Luau pins skip. TEST ONLY, 0 Studio Play frames, no Studio writes, no save and no publish.

## Owed on TahaLaptop Studio Play

1. Open the card page near an NPC: no talk prompt pokes through the cards; close the page and the prompt shows if still in range.
2. Stand where a truth find and an NPC prompt both want E: one opens, the other waits and is available on the next press.
3. Trigger two Guidance hints close together: first shows, second shows next with no overlap and none dropped.
4. Walk behind a wall or stall near a TownFolk walker: it does not twist fully around through the block and settles to its own facing.
5. Confirm no red Output from TalkBox, Guidance, GuidanceHud or People on boot, card open/close, double prompt and blocked look.
6. Earlier pass checklists remain owed.
