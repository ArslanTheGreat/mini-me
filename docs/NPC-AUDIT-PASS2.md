# NPC audit pass 2 (2026-12-17, BUCK)

Pass 2 of about 20. Code and tests commit: `d6313f6e`; close-out commit on top. **TEST ONLY: 0 Studio Play frames, no save, no publish.** `SAVE-LOCK.md` was read only and not edited (lock was held by PARTNER Buffy for Lost Meridian round 7). Studio and the bridge were not touched. Boofy's 13 read-only files and the 5 protected R6 body/movement files were not edited.

## Method

Twenty fresh rounds. For every round a new test under `scripts/test/test_npc_pass2_roundNN.py` was written first and confirmed failing on the old source; then BETA source was fixed (and the map copy mirrored where required), and the same test passed. Every test also keeps the existing pass 1 pins and older map pins green.

## Round ledger

| Round | Fault found | Fix | Test |
| --- | --- | --- | --- |
| 1 | `People.build(nil)` and non-table cfg crashed indexing `cfg.skin`; missing/empty `id` crashed later. | Table guard and non-empty string id guard return nil with a warning; valid config unchanged. | `test_npc_pass2_round01` |
| 2 | `shirtId`/`pantsId` accepted `math.huge`, NaN and fractional numbers. | Whole finite positive id check (`catalogId`) before setting Shirt/Pants. | `test_npc_pass2_round02` |
| 3 | `CastRigs` still contained the pass 68 R15 hand/tool welded prop builder. | Retired to one guarded print, returns 0; no Part, Weld, Motor6D, ROLES, tool or folder; VillageCavern call remains safe. Updated 4 stale CastRigs pins. | `test_npc_pass2_round03` |
| 4 | `People.build` accepted a non-Model rig result and a Model with no Humanoid. | Reject non-Model rig (Model class check) and missing Humanoid, destroy the bad result, return nil. | `test_npc_pass2_round04` |
| 5 | `People.place` assumed root and foot were BaseParts and crashed on folders. | BasePart check for root/foot; still pivot malformed rigs to floor. | `test_npc_pass2_round05` |
| 6 | `People.place` accepted infinite/NaN floor CFrame and moved the rig. | Finite position and LookVector guard before raycast/pivot; invalid CFrame leaves rig untouched. | `test_npc_pass2_round06` |
| 7 | `TownFolk.floorAt` and `clearAt` raycast/overlapped non-finite coordinates. | `finiteNumber` guards return nil/false before Raycast/Overlap; map copy matches BETA. | `test_npc_pass2_round07` |
| 8 | `TownFolk.findSpot` returned blocked/original x,z after the ring failed, standing NPCs on holes/blocked spots. | `findSpot` returns `nil, nil`; start skips that person with a warning. | `test_npc_pass2_round08` |
| 9 | Walker waypoints with no floor used `or 0`, floating the walker at y=3 and duplicating path work. | Validate every waypoint floor before building; skip walker with warning if missing floor or <2 points; keep validated path. | `test_npc_pass2_round09` |
| 10 | `NpcTalk.linesFor(nil)` / non-string name crashed `string.lower`. | Non-string names become empty and get the default lines; role matching unchanged. | `test_npc_pass2_round10` |
| 11 | `NpcTalk.start` trusted an existing `HG_Talk` child to be a RemoteEvent and crashed on Connect. | Wrong-class HG_Talk is destroyed and replaced with a RemoteEvent. | `test_npc_pass2_round11` |
| 12 | `NpcTalk` trusted an existing `HG_LastLine` child to be a StringValue. | Wrong-class HG_LastLine is destroyed and replaced with a StringValue. | `test_npc_pass2_round12` |
| 13 | Existing proper `HG_TalkPrompt` was reused without normalizing ActionText, distance, hold, line-of-sight, key or Enabled. | Common normalization for new and existing prompts, including Enabled=true and E key; valid existing prompt is reused. | `test_npc_pass2_round13` |
| 14 | `nameFor` accepted whitespace PersonName and could return empty string (TalkBox showed ITEM). | Trim names; blank PersonName falls back to DisplayName; empty fallback becomes Villager. | `test_npc_pass2_round14` |
| 15 | `Guidance.attach` returned nil for any existing QuestPrompt (wrong class or valid), never normalizing/wiring it or adding it to prompts. | Replace wrong-class prompt, reuse proper prompt, normalize fields, wire once with attribute guard, dedupe into prompts; BETA and map attach block match. | `test_npc_pass2_round15` |
| 16 | `TalkBox` watch froze a humanoid that appeared after the box opened without saving its speed, so close left it at 0. | Watch saves the new humanoid's current valid speed before zeroing; hide restores it. | `test_npc_pass2_round16` |
| 17 | `People.stand(nil)` crashed and re-standing stacked duplicate tracked entries. | Model/nil guard returns nil; re-stand removes the old tracked entry before insert. | `test_npc_pass2_round17` |
| 18 | `People.walkLoop` accepted NaN, infinite, negative or zero speed. | `safeWalkSpeed` falls back to 5 for non-finite/non-positive speed; valid speed kept. | `test_npc_pass2_round18` |
| 19 | `People.walkLoop` accepted non-Vector3, NaN waypoints and duplicate first two points (zero look direction). | Validate every waypoint finite Vector3; reject identical first two; valid loops still start. | `test_npc_pass2_round19` |
| 20 | Heartbeat applied NaN, infinite or negative dt into animation/turn math. | Heartbeat returns early for non-finite or negative dt; valid heartbeat still animates via joint C0. | `test_npc_pass2_round20` |

## Map copies and R6 rules

- BETA/map copies byte-identical for `People.luau`, `TownFolk.luau`, `NpcTalk.luau`, `CastRigs.luau`, `TalkBox.luau`.
- `Guidance.luau` map copy keeps its existing platform/layout differences; its `attach` block matches BETA byte-for-byte.
- R6 only, joint `C0` only; no `Right Shoulder.Transform`, no R15, no welded fake parts, no trail/aura, no painterly textures. No read-only Boofy file or protected R6 body/movement file edited.

## Checks

- All 20 `test_npc_pass2_roundNN` tests failed first on old source, then passed after fixes.
- `test_npc_pass1` 15 OK; touched `test_map_pass10_round20`, `test_map_pass11_round7`, `test_map_pass11_round6`, `test_map_pass10_round3`, `test_map_pass10_round4`, `test_map_pass15_round11`, `test_map_pass19_round3`, `test_map_pass8_round8`, `test_map_pass8_round9`, `test_map_pass9_round3`, `test_map_pass13_round12`, `test_map_pass14_round16`, `test_map_pass17_round8`, `test_map_pass19_round15`, `test_map_pass16_round13`, `test_map_pass18_round6`, `test_talk_box`, `test_r6_audit_round18`, `test_map_pass17_round16`, `test_map_pass4_round5`, `test_map_pass5_round20`, `test_map_pass9_round20` OK.
- Updated stale CastRigs pins: `test_map_pass11_round19`, `test_map_pass11_carry_round19`, `test_map_pass12_repo_round12`, `test_map_pass19_round5`.
- Full suite: `Ran 3733 tests`, `FAILED (failures=59, errors=5, skipped=23)` on this Windows workspace; none of the failures are in the NPC lane (all are environment/outside-lane: Windows path/checksum/backend/movement baseline Python alias, optional card font, old board/heading rules). Count mirror synced to **3733** after close-out; proof ledger check clean.
- `test_all_luau_parse` skipped (no `luau-analyze`/`luau-lsp` in this workspace); changed Luau files were run through the Luau binary in focused headless tests.

## Studio Play checks still owed (0 frames)

Capture in `captures/npc-pass2/` when Studio is free:

- Boot: `[Cast] 0 rigs built: stock R6 folk carry no welded tools`; 9 R6 folk built; `[NpcTalk]` prompt count matches; zero Output errors.
- Look/placement: blocky classic R6 bodies, flat classic clothing, no R15/welds/tools/head names; standers still >=10 studs apart and clear of lanes/props; walkers stay on floor (no waypoint floats at y=3); bad floor spots are skipped with a warning instead of bunched or blocked.
- Talk: E/tap generic `Villager` prompt opens box and reveals name only after talk; existing prompt has ActionText Talk, hold 0, range 10, no line-of-sight, E key, Enabled; wrong-class HG_Talk/HG_LastLine recovers; blank name shows a sensible fallback (not ITEM); manual close reopens; second press closes; hidden Deep Well girls still get no prompt.
- Quest prompt: Guidance quest prompt on board/Marlow/Sedge/Bram is enabled when expected, wrong-class prompt is replaced, accept still works.
- TalkBox walk freeze: opening talk before respawn/character then closing restores walk speed; no frozen player.
- Idle: C0 sway/head/body turn and walker gait still animate; bad heartbeat dt ignored; no `.Transform` writes; zero Output errors.
