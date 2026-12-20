# NPC audit pass 69 - TEST ONLY

Base after fresh origin fetch before start: origin unchanged at `21e398e38`.
Fresh origin before push: `a54cb8bf2` (card audit pass 80, pickaxe feel passes 114 and 115) fetched and merged keeping both sides; final count mirror `11338` (origin 11318 + 20 pass 69 tests).
Mode: TEST ONLY, 0 Studio Play frames, no Studio writes, no save and no publish.
No NPC source file changed. Only test mocks and one stale old test assertion changed; `People.luau`, `NpcTalk.luau` and `TalkBox.luau` BETA and map copies stay byte-identical.

## Trusted setup in two plain lines for Arslan

Trust the setup with real Luau on PATH.
Without Luau the runtime NPC tests are skipped, so a green run there hides real faults.

## Target 1 - two runs and the 51 differing tests

Saved logs in `captures/npc-audit-pass69/`:

| run | setup | result before fix | log |
| --- | --- | --- | --- |
| without Luau | no binary on PATH | `Ran 1367 tests OK (skipped=186)` | `npc-no-luau.log` |
| with Luau | real Luau 0.749 on PATH | `Ran 1367 tests FAILED (failures=51, skipped=12)` | `npc-with-luau.log` |

After the mock fixes both setups give no failures:

| run | setup | result after fix | log |
| --- | --- | --- | --- |
| without Luau | no binary on PATH | `Ran 1387 tests OK (skipped=186)` | `npc-no-luau-after.log` |
| with Luau | real Luau 0.749 on PATH | `Ran 1387 tests OK (skipped=12)` | `npc-with-luau-after.log` |

The 51 differing tests are the exact 51 rows in `captures/npc-audit-pass69/diff-tests.tsv` and in the table below.

| # | module | test | side wrong | group |
| --- | --- | --- | --- | --- |
| 01 | `test_npc_pass1.NpcPass1Headless` | `test_people_build_stand_idle_and_walk_in_luau` | test mock too thin | A People |
| 02 | `test_npc_pass1_round10.NpcPass1Round10` | `test_people_idle_is_c0_only` | test mock too thin | A People |
| 03 | `test_npc_pass1_round11.NpcPass1Round11` | `test_walker_guards_and_c0_gait` | test mock too thin | A People |
| 04 | `test_npc_pass22_round09.NpcPass22Round09` | `test_heartbeat_player_position_pcall` | test mock too thin | A People |
| 05 | `test_npc_pass22_round12.NpcPass22Round12` | `test_heartbeat_moveto_pcall` | test mock too thin | A People |
| 06 | `test_npc_pass23_round10.NpcPass23Round10` | `test_second_press_close_pcall` | test mock too thin | B NpcTalk |
| 07 | `test_npc_pass23_round15.NpcPass23Round15` | `test_idle_root_parent_pcall` | test mock too thin | A People |
| 08 | `test_npc_pass23_round16.NpcPass23Round16` | `test_stuck_teleport_cframe_pcall` | test mock too thin | A People |
| 09 | `test_npc_pass23_round17.NpcPass23Round17` | `test_heartbeat_character_pcall` | test mock too thin | A People |
| 10 | `test_npc_pass2_round03.NpcPass2Round03` | `test_idle_head_yaw_axis_and_offset` | test mock too thin | A People |
| 11 | `test_npc_pass2_round04.NpcPass2Round04` | `test_walk_gait_pitch_axis` | test mock too thin | A People |
| 12 | `test_npc_pass2_round05.NpcPass2Round05` | `test_walker_pauses_for_nearby_player` | test mock too thin | A People |
| 13 | `test_npc_pass3_round05.NpcPass3Round05` | `test_resume_after_pause` | test mock too thin | A People |
| 14 | `test_npc_pass3_round06.NpcPass3Round06` | `test_vertical_pause_gate` | test mock too thin | A People |
| 15 | `test_npc_pass3_round07.NpcPass3Round07` | `test_stride_scales_with_speed` | test mock too thin | A People |
| 16 | `test_npc_pass3_round08.NpcPass3Round08` | `test_waypoint_radius` | test mock too thin | A People |
| 17 | `test_npc_pass4_round02.NpcPass4Round02` | `test_idle_blink` | test mock too thin | A People |
| 18 | `test_npc_pass4_round03.NpcPass4Round03` | `test_idle_weight_shift` | test mock too thin | A People |
| 19 | `test_npc_pass4_round04.NpcPass4Round04` | `test_ambient_idle_look` | test mock too thin | A People |
| 20 | `test_npc_pass4_round05.NpcPass4Round05` | `test_walk_head_bob` | test mock too thin | A People |
| 21 | `test_npc_pass4_round07.NpcPass4Round07` | `test_waypoint_rest` | test mock too thin | A People |
| 22 | `test_npc_pass4_round13.NpcPass4Round13` | `test_stander_turn_level_gate` | test mock too thin | A People |
| 23 | `test_npc_pass4_round15.NpcPass4Round15` | `test_walk_blink` | test mock too thin | A People |
| 24 | `test_npc_pass4_round16.NpcPass4Round16` | `test_close_clears_last_line` | test mock too thin | B NpcTalk |
| 25 | `test_npc_pass5_round06.NpcPass5Round06` | `test_double_blink` | test mock too thin | A People |
| 26 | `test_npc_pass5_round07.NpcPass5Round07` | `test_idle_attentive_still` | test mock too thin | A People |
| 27 | `test_npc_pass5_round08.NpcPass5Round08` | `test_walk_bob_speed` | test mock too thin | A People |
| 28 | `test_npc_pass5_round09.NpcPass5Round09` | `test_area_scan_range` | test mock too thin | A People |
| 29 | `test_npc_pass5_round10.NpcPass5Round10` | `test_walk_shoulder_roll` | test mock too thin | A People |
| 30 | `test_npc_pass6_round04.NpcPass6Round04` | `test_breath_role` | test mock too thin | A People |
| 31 | `test_npc_pass6_round05.NpcPass6Round05` | `test_paused_stride_still` | test mock too thin | A People |
| 32 | `test_npc_pass6_round06.NpcPass6Round06` | `test_walk_root_roll` | test mock too thin | A People |
| 33 | `test_npc_pass6_round07.NpcPass6Round07` | `test_shoulder_speed` | test mock too thin | A People |
| 34 | `test_npc_pass6_round08.NpcPass6Round08` | `test_sway_area` | test mock too thin | A People |
| 35 | `test_npc_pass6_round10.NpcPass6Round10` | `test_stuck_dt` | test mock too thin | A People |
| 36 | `test_npc_pass7_round04.NpcPass7Round04` | `test_attentive_breath` | test mock too thin | A People |
| 37 | `test_npc_pass7_round05.NpcPass7Round05` | `test_paused_looks_at_player` | test mock too thin | A People |
| 38 | `test_npc_pass7_round06.NpcPass7Round06` | `test_walker_separation` | test mock too thin | A People |
| 39 | `test_npc_pass7_round07.NpcPass7Round07` | `test_nudge_reset` | test mock too thin | A People |
| 40 | `test_npc_pass7_round11.NpcPass7Round11` | `test_start_keeps_state` | test mock too thin | B NpcTalk |
| 41 | `test_npc_pass7_round13.NpcPass7Round13` | `test_talk_hold_attr` | test mock too thin | B NpcTalk |
| 42 | `test_npc_pass7_round14.NpcPass7Round14` | `test_people_honours_hold` | test mock too thin | A People |
| 43 | `test_npc_pass7_round17.NpcPass7Round17` | `test_long_name` | test stale assertion | C TalkBox |
| 44 | `test_npc_pass8_round04.NpcPass8Round04` | `test_waypoint_resets_nudges` | test mock too thin | A People |
| 45 | `test_npc_pass8_round05.NpcPass8Round05` | `test_rest_turns_to_player` | test mock too thin | A People |
| 46 | `test_npc_pass8_round06.NpcPass8Round06` | `test_nonfinite_hold` | test mock too thin | A People |
| 47 | `test_npc_pass8_round07.NpcPass8Round07` | `test_equal_name_walkers` | test mock too thin | A People |
| 48 | `test_npc_pass8_round08.NpcPass8Round08` | `test_player_leaving_clears` | test mock too thin | B NpcTalk |
| 49 | `test_npc_pass8_round09.NpcPass8Round09` | `test_switch_speaker_clears_old` | test mock too thin | B NpcTalk |
| 50 | `test_npc_pass9_round04.NpcPass9Round04` | `test_bad_player_root_skipped` | test mock too thin | A People |
| 51 | `test_npc_pass9_round05.NpcPass9Round05` | `test_idle_missing_root` | test mock too thin | A People |

## Target 2 - side wrong, groups and counts

| group | count | side wrong | cause | fix |
| --- | --- | --- | --- | --- |
| A People runtime tests | 44 | test mock too thin | `PEOPLE_SHIM` and the inline pass 1 shim had no `Instance:IsDescendantOf`. `People.walkerAlive` calls `model:IsDescendantOf(workspace)` inside `pcall`; the missing method returned false, so every tracked model was removed on the first Heartbeat before idle, walk, pause, blink, sway, stride, rest or nudge code ran. | Add `IsDescendantOf` to both shims: walk the real parent chain and treat the test's dummy parent table as under `workspace`. |
| B NpcTalk runtime tests | 6 | test mock too thin | Plain test player was `{ Name = "Tester" }` with no numeric `UserId`. `publishHolds` picked a nil owner id and cleared `HG_TalkHold`. The shared frozen `os.clock` at 10 also made a second prompt press look like the same touch tap inside the 0.35 s `DOUBLE_EVENT` guard. | Add `UserId = 101` to those six player mocks and set `NOW = 11` before a real second press. Real Roblox Player always has a numeric UserId and real time advances between presses. |
| C TalkBox long-name test | 1 | test stale assertion | The old test expected 18 letters plus three dots (21 characters), but TalkBox since pass 45 caps the whole name at `MAX_NAME = 18` including the ellipsis. | Expect 15 letters plus `...` and assert the total stays at most 18. Source unchanged; test is not weaker, it now matches the current contract. |
| NPC code faults | 0 | none | No NPC code fault found for the 51. | No source edit. |

Totals: **44 + 6 + 1 = 51** test-side faults; **0** NPC code faults.

## Target 3 - what changed

- `scripts/test/npc_v794_helpers.py`: `PEOPLE_SHIM` `newInstance` adds `IsDescendantOf(ancestor)` with parent-chain walk and a `WORKSPACE_REF` dummy-parent workspace stand-in; no change to `NPC_SHIM` or `talkbox_shim`.
- `scripts/test/test_npc_pass1.py`: inline `PEOPLE_SHIM` gets the same `IsDescendantOf` method and workspace reference.
- `scripts/test/test_npc_pass23_round10.py`, `test_npc_pass4_round16.py`, `test_npc_pass7_round11.py`, `test_npc_pass7_round13.py`, `test_npc_pass8_round08.py`, `test_npc_pass8_round09.py`: player mock adds `UserId = 101`; the four tests that press twice add `NOW = 11` before the separate second press.
- `scripts/test/test_npc_pass7_round17.py`: long-name assertion matches the current 18-character total cap (15 letters + `...`) and adds a length cap check.
- Added `scripts/test/npc_pass69_helpers.py` and `scripts/test/test_npc_pass69_round01.py` .. `round20.py` with the 51-case list, group counts, two-run log check, trust-line check, hash guard and byte-pair contract.
- No edit to `People.luau`, `NpcTalk.luau`, `TalkBox.luau`, `DeepWellClient.luau`, any read-only HUD name, `Pickaxe.luau`, `Tools.luau` or `PickaxeJuice.luau`.

## Target 4 - rounds, checks and close-out

- 20 fail-first rounds on clean pre-fix files at `21e398e38`: `Ran 20 tests FAILED (failures=20)`.
- Focused pass 69 after fix with real Luau on PATH: `Ran 20 tests OK`.
- Focused pass 69 after fix without Luau: `Ran 20 tests OK` (runtime cases skip inside old-test runs).
- All NPC suite with real Luau: `Ran 1387 tests OK (skipped=12)`; without Luau: `Ran 1387 tests OK (skipped=186)`.
- Read-only HUD guard: `docs/HUD-READONLY-HASHES.json` stays 26 hashes for 13 names and matches live; `GuidanceHud.luau` at `ca1f...`, `HudLayout.luau` at `ffa0...` untouched.
- BETA/map `People.luau`, `NpcTalk.luau` and `TalkBox.luau` byte-identical.
- Protected `Pickaxe.luau`, `Tools.luau`, `PickaxeJuice.luau` untouched; no movement or mine work.
- 20 `npc pass 69` TEST ONLY ledger rows; `proof_ledger.py --check` clean; `queue_check.py` `QUEUE OK`; final count mirror `11338` after fresh origin merge.
- Trusted setup for the team from now on: **real Luau on PATH**. A green run without Luau is weaker because all runtime NPC cases are skipped; use the with-Luau run as the real gate.
- Owed on TahaLaptop Studio Play: none new for pass 69 (test-only mock fixes); earlier pass Studio Play checklists remain owed.
