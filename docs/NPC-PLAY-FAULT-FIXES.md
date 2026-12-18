## NPC Studio Play fault fixes (2026-12-18 16:11 CST, BUCK)

Source: `captures/studio-play-walkaround/report.md` section 11 and Fault 6. Fault fix, not an audit pass: no NPC pass 28 started; pass 27 guards and tests still pass. TEST ONLY, 0 Studio Play frames, no save, no publish. Commit `0a85ff126`.

### Fixes

1. **R6 blocky rig (People).** `People.build` now checks the created rig with `r6RigOk`: R6 rig type when present, exactly 7 `BasePart`s including HumanoidRootPart, Head/Torso/Left Arm/Right Arm/Left Leg/Right Leg present, and no R15 or LEGO-hand part names (`UpperTorso`, `LowerTorso`, `Left Hand`, `Right Hand`, arm/leg upper/lower/foot parts). If the platform returns anything else it destroys that model, retries `CreateHumanoidModelFromDescription(desc, Enum.HumanoidRigType.R6)` once, and rejects the build if still not seven-part R6. Outfits stay per-person catalog outfits because active tests pin them; the requested all-black jacket/pants is **not** applied here.
2. **Talk header name (NpcTalk).** Added `NpcTalk.NAMES` keyed by `PersonId` (sweeper = Pip, shopkeeper = Marlow, etc.). When `PersonName` is nil or blank but `PersonId` reads, `nameFor` returns the proper name instead of the raw model fallback (`Person_sweeper` -> `PERSON SWEEPER`). Existing pass 6 and pass 21 fallbacks stay.
3. **Mouse click/tap (NpcTalk).** Every person/cast model gets a `ClickDetector` named `HG_TalkClick` on its Torso/Head/HumanoidRootPart (or first BasePart), `CanQuery = true` on that part and `MaxActivationDistance = NpcTalk.REACH`. `MouseClick` calls `clickSpeak`, which mirrors the prompt talk logic: second press closes, previous speaker cleanup, hold attribute, `HG_LastLine`, talk count, and `HG_Talk`RemoteEvent FireClient.
4. **HG_Cast "Bram Oakes" (NpcTalk).** Add `inCast` / `isCastNpc` for models under `HG_Cast` (still excluding `Girl_` models), keep `isPerson`'s Humanoid requirement unchanged, change the model loop to `if isPerson(model) or isCastNpc(model) then`, and adopt an existing baked `TalkPrompt` child as the prompt without overwriting its ObjectText. The existing trigger then opens `HG_Talk` like any person prompt.
5. **Shopkeeper prompts both reachable (Guidance + NpcTalk).** Both `QuestPrompt` branches in `Guidance.attach` set `Priority = 10` inside `pcall` and set `Exclusivity = Enum.ProximityPromptExclusivity.OnePerButton`; `NpcTalk` sets `OnePerButton` on its Talk prompt. G (quest) and E (talk) prompts now show together for the same shopkeeper.

### Files

BETA and map copies changed together:
- `projects/hidden-gems-beta/src/server/People.luau` + `projects/hidden-gems/Server/People.luau` (byte-identical)
- `projects/hidden-gems-beta/src/server/NpcTalk.luau` + `projects/hidden-gems/Server/NpcTalk.luau` (byte-identical)
- `projects/hidden-gems-beta/src/server/Guidance.luau` + `projects/hidden-gems/Server/Guidance.luau` (same fix; map place branches kept)

Unchanged byte-identical pairs verified with `cmp`: TownFolk, TalkBox, DeepWell, CastRigs, TownDresser. No Boofy read-only file, protected `Pickaxe.luau`, `SAVE-LOCK.md`, or movement file touched.

### Failing-first and checks

Focused test: `scripts/test/test_npc_play_fault_fixes.py` (5 tests, one per fault).

- Failing first (`captures/npc-play-fixes/failing-first.log`): `Ran 5 tests in 0.003s` -> `FAILED (failures=5)` (all five tests failed before the fixes).
- Focused after fixes (`captures/npc-play-fixes/focused.log`): `Ran 5 tests in 0.004s` -> `OK`.
- All NPC suite (`captures/npc-play-fixes/all-npc.log`): `python3 -m unittest discover -s scripts/test -t . -p 'test_npc*.py'` -> `Ran 552 tests in 0.341s` -> `OK (skipped=172)`.

No Luau binary is installed in this cloud VM (`.tools/luau` absent), so the headless Luau specs in the NPC suite skip here; the focused checks that ran are Python source checks against BETA and map files. Real Studio Play on TahaLaptop is still owed for all five faults.

### Remaining for TahaLaptop Play check

- Confirm all nine TownFolk are seven-part R6 with no R15 or LEGO hands in a fresh Play.
- Talk to Pip (sweeper): header must read `PIP`, not `PERSON SWEEPER`.
- Click/tap an NPC: talk box opens and second click/tap closes it; E prompt still opens it.
- Talk to HG_Cast Bram Oakes: prompt shows a talk box and lines; custom prompt text kept.
- Talk to the shopkeeper: both G quest prompt and E talk prompt are visible/reachable.

### Owner decision needed

The owner asked for black jacket and black pants on TownFolk. Active tests (`test_npc_pass1_round03.py`, `test_npc_pass3_round02.py`, and others) pin the unique per-person catalog outfits (Marlow, Pip, Sedge, etc.). Changing every townsperson to uniform black would break those pinned tests, so outfits were not changed. Owner should say whether to keep the catalog outfits or override them and update the pins.
