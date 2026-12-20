# NPC audit pass 58 - TEST ONLY

Base fresh origin: `d35355ce0`. Fix/tests: `bb099e726`.
Mode: TEST ONLY, 0 Studio Play frames, no Studio writes, no save and no publish.

## Scope (four targets)

1. **Guidance 3 second hint gap.** `Guidance.luau` adds `clearHint`: it writes empty `Q_NpcHint` then drops the queue and bumps the token. A third hint arriving inside the gap now inserts into the queue and returns while busy, never dropped. A clear during the gap cancels the rest, and the old delayed task exits because its token no longer matches. `GuidanceHud.luau` adds `clearHints`, which empties the client queue, bumps `hintSerial`, resets busy, hides and clears `HintBanner` and clears `HintText`. An empty `Q_NpcHint` change now calls `clearHints`, and an old banner timer cannot show a ghost after the serial bump.
2. **TalkBox held prompt range after card page close.** `TalkBox.luau` adds `promptInRange`, which measures the player's `HumanoidRootPart` against the `ProximityPrompt` parent `BasePart` or `Attachment` within `MaxActivationDistance` plus a 0.75 stud margin. Restore enables a held prompt only when it is still alive and in range. A destroyed prompt or a player who walked away is dropped clean without being enabled. `heldTalkPrompts` is reset before the restore loop, so a prompt shows at most once after close.
3. **TalkBox shared E key.** `TalkBox.luau` listens to `PromptTriggered` for non-talk `E` prompts, records `otherKeyTriggeredAt`, and refreshes the talk prompt gate. A 0.15 second cooldown (`otherKeyCooling`) holds talk prompts briefly after another `E` prompt fires, so only one prompt fires on that press. `watch` refreshes every Heartbeat and restores the talk prompt after the cooldown, so it works on the next press with no lost prompt.
4. **People facingBlocked raycast cost.** `People.luau` adds `FACING_CHECK_INTERVAL = 0.25`, `FACING_RAY_BUDGET = 4`, `takeFacingRayBudget`, and per-entry cache fields `__facingAt`, `__facingBlocked`, `__facingTarget`. A repeated look within the interval and target tolerance returns the cached result before `workspace:Raycast`. Across all NPCs and players the shared budget allows at most 4 rays per 0.25 second window, at most 16 rays per second. When the budget is spent, the function returns the cached result or true (safe block) and does no ray. The tests prove the cache-before-ray order, the budget reset/decrement and the exhausted-budget path.

## Rounds (20, fail-first)

| round | area | fix | proof |
| --- | --- | --- | --- |
| 01 | Guidance clearHint cancels the hint and queue together | Guidance adds clearHint to set Q_NpcHint empty and dropHintQueue with a bumped token. | `captures/npc-audit-pass58/round-01/` TEST ONLY |
| 02 | Guidance both terminal branches clear queued hints | Both terminal branches call clearHint after the literal empty attribute line. | `captures/npc-audit-pass58/round-02/` TEST ONLY |
| 03 | Guidance third hint inside the gap queues without drop | queueHint explicitly inserts into the queue and returns while busy. | `captures/npc-audit-pass58/round-03/` TEST ONLY |
| 04 | Guidance keeps the 3 second gap and invalidates old timer | HINT_GAP_SECONDS stays 3; clearHint bumps hintToken and the delayed task checks the token. | `captures/npc-audit-pass58/round-04/` TEST ONLY |
| 05 | GuidanceHud clearHints hides banner and empties queue | Added clearHints: empty queue, bump serial, clear busy, text, visibility and HintText attribute. | `captures/npc-audit-pass58/round-05/` TEST ONLY |
| 06 | GuidanceHud empty Q_NpcHint reaches clearHints | queueHintText now calls clearHints when text is empty and only ignores non-strings. | `captures/npc-audit-pass58/round-06/` TEST ONLY |
| 07 | GuidanceHud old timer cannot show a ghost after clear | clearHints bumps hintSerial; the show timer exits when hintSerial differs from its serial. | `captures/npc-audit-pass58/round-07/` TEST ONLY |
| 08 | TalkBox promptInRange checks player root and prompt parent | Added promptInRange with MaxActivationDistance, HumanoidRootPart, BasePart and Attachment positions, and margin. | `captures/npc-audit-pass58/round-08/` TEST ONLY |
| 09 | TalkBox restores held prompt only if still in range | Restore loop requires promptInRange(prompt) before the existing Enabled=false -> true step. | `captures/npc-audit-pass58/round-09/` TEST ONLY |
| 10 | TalkBox promptInRange drops clean on missing root or parent | promptInRange returns false in pcall for bad prompt, missing root, missing position and errors. | `captures/npc-audit-pass58/round-10/` TEST ONLY |
| 11 | TalkBox held prompt shows at most once after close | heldTalkPrompts is cleared before the single restore loop; only one Enabled=true assignment exists inside it. | `captures/npc-audit-pass58/round-11/` TEST ONLY |
| 12 | TalkBox watches PromptTriggered for another E prompt | TalkBox connects PromptTriggered, records os.clock when sharesTalkKey fires and refreshes the gate. | `captures/npc-audit-pass58/round-12/` TEST ONLY |
| 13 | TalkBox shared E cooldown blocks the talk gate briefly | Added OTHER_KEY_COOLDOWN_SECONDS 0.15, otherKeyCooling and a blocked check in refreshTalkPrompts. | `captures/npc-audit-pass58/round-13/` TEST ONLY |
| 14 | TalkBox watch loop restores prompt after cooldown | watch refreshes every Heartbeat; cooldown expires and refreshTalkPrompts restores the prompt. | `captures/npc-audit-pass58/round-14/` TEST ONLY |
| 15 | TalkBox PromptShown honors shared E cooldown | PromptShown holds talk prompts while talkPromptGateBlocked or otherKeyCooling is true. | `captures/npc-audit-pass58/round-15/` TEST ONLY |
| 16 | People declares facing cache interval and shared ray budget | Added FACING_CHECK_INTERVAL 0.25, FACING_RAY_BUDGET 4 and budget state. | `captures/npc-audit-pass58/round-16/` TEST ONLY |
| 17 | People facingBlocked uses cached result before raycast | facingBlocked checks cached time, target and result before workspace:Raycast and stores new cache fields. | `captures/npc-audit-pass58/round-17/` TEST ONLY |
| 18 | People shared facing budget resets per interval and decrements per ray | takeFacingRayBudget resets once per interval, rejects when empty and decrements before the ray. | `captures/npc-audit-pass58/round-18/` TEST ONLY |
| 19 | People budget exhaustion returns cache or safe block | When takeFacingRayBudget fails, facingBlocked returns cached boolean or true before the raycast line. | `captures/npc-audit-pass58/round-19/` TEST ONLY |
| 20 | BETA and map copies stay identical and TownFolk keeps People path | TalkBox, Guidance, GuidanceHud, People and TownFolk pairs match byte-for-byte; protected files absent from diff. | `captures/npc-audit-pass58/round-20/` TEST ONLY |

## Checks

- Fail-first against pre-fix HEAD `d35355ce0`: `Ran 20 tests FAILED (failures=20)`.
- Focused pass 58 on edited tree: `Ran 20 tests OK`.
- All NPC suite: `Ran 1172 tests OK (skipped=172)`.
- BETA/map byte-identical: `TalkBox.luau`, `Guidance.luau`, `GuidanceHud.luau`, `People.luau`, `TownFolk.luau`.
- No old pins needed a refresh.
- 20 `npc pass 58` TEST ONLY rows in `docs/PROOF-LEDGER.md`; `python3 scripts/proof_ledger.py --check` clean; `python3 scripts/queue_check.py` -> `QUEUE OK`.
- No Luau binary on this VM, so runtime Luau pins skip. TEST ONLY, 0 Studio Play frames, no Studio writes, no save and no publish.

## Owed on TahaLaptop Studio Play

1. Trigger two Guidance hints close together, then add a third inside the 3 second gap: hints show 3 seconds apart and the third shows next.
2. Clear Guidance during the gap: the rest cancel and no ghost banner remains.
3. Open a card page beside an NPC, close it while still in range: the prompt shows once.
4. Walk away while the prompt is held, then close the page: the prompt does not come back.
5. Stand where another E prompt and an NPC prompt both want E: one fires, the other returns and works on the next press.
6. Watch several walkers near walls and stalls: look-at blocks through walls, and phone frame time stays sane with cached and budgeted rays.
7. Confirm no red Output from TalkBox, Guidance, GuidanceHud or People. Earlier pass checklists remain owed.
