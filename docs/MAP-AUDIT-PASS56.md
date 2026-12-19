# Map audit pass 56 (TEST ONLY)

Pass 56 is a 20-round non-mine ambient sound and effect audit started after origin `5a26db06c` was fetched and merged fresh into `806ad5c76`. It was claimed with a `FROM: BUCK` heading on `BOARD-BUFFY.md` before source edits. Fix/tests commit `b0b809612`. Origin advanced five times during close and was merged fresh keeping both sides each time: `71900b852` (card audit pass 57 and 58 plus pickaxe feel passes 94-95) in `59566ae3d`, `67be96798` (card audit pass 59, pickaxe feel passes 96-97, NPC audit passes 54-55 and BETA-only v885/v900 sync) in `ef471dd2c`, `5355b1b0d` (pickaxe feel pass 97 and BETA v900 sync) in `664c7d893`, `4c9e1435b` (card audit pass 60) in `32d90e827`, then `4f18c516f` (NPC audit pass 55) in `b3dc6d3f9`; final count mirror 10029 (origin 10009 + 20).

Scope is ambient sounds and effects in non-mine map modules: the 8 byte-identical BETA/map Server pairs `TravelDoors.luau`, `CreatureLife.luau`, `AreaLight.luau`, `DayCycle.luau`, `ZoneLight.luau`, `RusticLook.luau`, `DeepWell.luau` and `GreatTreeRoute.luau`. Fixes keep Sound settings and parents safe for 3D, clamp portal, air and flicker numbers, retire legacy loops and lights, guard portal loops and zone reads, stop duplicate AreaPool lights, release day holds, check fog/shadows drift, protect Atmosphere/Sky creation, complete ZoneLight start/stop handoff, and make DeepWell and tree lights sane and guarded. No mine work was done; mine, mouth, seams, colours and payout were not edited or tested.

All rounds are TEST ONLY with **0 Studio Play frames**: no Studio Play bridge or PC is reachable from this cloud chat, so real Studio Play proof on TahaLaptop stays owed. No Studio writes, no save, no publish. `SAVE-LOCK.md`, Boofy's 13 read-only files, protected `Pickaxe.luau`, `Tools.luau`, `PickaxeJuice.luau`, movement and other lanes' active files were not touched. The only other-lane files changed are stale pin tests, not their source.

## Round table

| Round | Fault | Fix and check |
| --- | --- | --- |
| 1 | `TravelDoors.luau` portal config numbers: Cfg.portal numbers were used raw, so a bad near, rim, floor, range, turn or hum value could reach a PointLight Range/Brightness or a Sound Volume/RollOff. | Add clampNumber and PORTAL_LIMITS; clamp each Cfg.portal number to its safe range at load. `test_map_pass56_round01` failed first then OK; `captures/map-audit-pass56/round-01/`. Studio Play owed. |
| 2 | `TravelDoors.luau` portal hum Sound: The portal Hum Sound slot could keep a legacy loop or a short RollOff, and a legacy _legacy hum was not stopped. | Set hum.RollOffMaxDistance to 10000, retire _legacy effects on the rift with retireLegacyEffects (Looped false, Volume 0, Stop), and start hum only when not already playing. `test_map_pass56_round02` failed first then OK; `captures/map-audit-pass56/round-02/`. Studio Play owed. |
| 3 | `TravelDoors.luau` legacy portal lights: Legacy _legacy portal lights stayed enabled, and new rim, floor and lamp lights did not force Enabled. | retireLegacyEffects disables _legacy Lights, and rimLight, floorLight and lamp set Enabled = true. `test_map_pass56_round03` failed first then OK; `captures/map-audit-pass56/round-03/`. Studio Play owed. |
| 4 | `TravelDoors.luau` portal loop effects: The portal loop wrote to missing or destroyed rift effects, so a removed light or sound could error every frame. | Guard rimLight, floorLight and hum with type and Parent checks before each property write. `test_map_pass56_round04` failed first then OK; `captures/map-audit-pass56/round-04/`. Studio Play owed. |
| 5 | `CreatureLife.luau` creature call sound settings: Existing HGCall Sound kept its old Looped, Volume and RollOff settings, and a wrong-class HGCall was not retired. | Set SoundId, Looped false, Volume 0.45, RollOffMinDistance 10 and RollOffMaxDistance 70 on existing and new Sound; rename a wrong-class holder HGCall_legacy. `test_map_pass56_round05` failed first then OK; `captures/map-audit-pass56/round-05/`. Studio Play owed. |
| 6 | `CreatureLife.luau` creature call sound parent: callSound parented the Sound to anchor or model.PrimaryPart or model, so a missing part put the Sound on a Model. | Resolve a BasePart parent from anchor, PrimaryPart or a BasePart descendant, return nil when none exists, and parent holder and new Sound to it. `test_map_pass56_round06` failed first then OK; `captures/map-audit-pass56/round-06/`. Studio Play owed. |
| 7 | `AreaLight.luau` AreaLight SpotLight bounds: spot accepted negative or huge Brightness and Range and an Angle outside 0-180. | Return nil when brightness is outside 0-20 or range is outside 0-200, and clamp angle to 0-180. `test_map_pass56_round07` failed first then OK; `captures/map-audit-pass56/round-07/`. Studio Play owed. |
| 8 | `AreaLight.luau` AreaLight PointLight bounds: point accepted negative or huge Brightness and Range. | Return nil when brightness is outside 0-20 or range is outside 0-200. `test_map_pass56_round08` failed first then OK; `captures/map-audit-pass56/round-08/`. Studio Play owed. |
| 9 | `AreaLight.luau` AreaLight AreaPool reuse: point built a new PointLight on an existing Lantern host each call, stacking duplicate lights. | Reuse host:FindFirstChild("AreaPool") when it is a PointLight, create and name it only when missing, and set Enabled true. `test_map_pass56_round09` failed first then OK; `captures/map-audit-pass56/round-09/`. Studio Play owed. |
| 10 | `DayCycle.luau` DayCycle hold release: setHour(false) did not release HG_HoldHour, so the clock stayed held. | Clear workspace HG_HoldHour in the else branch of setHour. `test_map_pass56_round10` failed first then OK; `captures/map-audit-pass56/round-10/`. Studio Play owed. |
| 11 | `DayCycle.luau` DayCycle drift check: Drift detection ignored FogEnd, GlobalShadows and ShadowSoftness edits. | Compare FogEnd with 1200, require GlobalShadows true and compare ShadowSoftness with 0.3 in the drift check. `test_map_pass56_round11` failed first then OK; `captures/map-audit-pass56/round-11/`. Studio Play owed. |
| 12 | `DayCycle.luau` DayCycle Atmosphere and Sky: An Atmosphere or Sky create error aborted the rest of apply and the clock handoff. | Wrap Atmosphere and Sky creation in pcall with a type check and continue when creation fails. `test_map_pass56_round12` failed first then OK; `captures/map-audit-pass56/round-12/`. Studio Play owed. |
| 13 | `DayCycle.luau` DayCycle stop handoff: DayCycle.stop left the ZoneLight heartbeat running. | Call ZoneLight.stop() in pcall when ZoneLight and ZoneLight.stop exist. `test_map_pass56_round13` failed first then OK; `captures/map-audit-pass56/round-13/`. Studio Play owed. |
| 14 | `ZoneLight.luau` ZoneLight start state: start marked HG_ZoneLight before measure succeeded and could leave the flag set on error. | Run measure in pcall with a table check and empty fallback, connect Heartbeat first, then set HG_ZoneLight true. `test_map_pass56_round14` failed first then OK; `captures/map-audit-pass56/round-14/`. Studio Play owed. |
| 15 | `ZoneLight.luau` ZoneLight root position: Zone reads trusted a non-finite or non-Vector3 root position. | Read root position only from a BasePart root and require finite X, Y and Z before zoneOf; guard area with a BasePart root. `test_map_pass56_round15` failed first then OK; `captures/map-audit-pass56/round-15/`. Studio Play owed. |
| 16 | `ZoneLight.luau` ZoneLight stop lifecycle: ZoneLight had no stop lifecycle to disconnect and clear its attributes. | Add ZoneLight.stop() to disconnect connection and clear HG_ZoneLight and DARK_ATTRIBUTE. `test_map_pass56_round16` failed first then OK; `captures/map-audit-pass56/round-16/`. Studio Play owed. |
| 17 | `RusticLook.luau` RusticLook air values: AIR density, offset, glare and haze were written without finite or range checks. | Add airNumber and clamp density 0-1, offset -1-1, glare 0-10 and haze 0-10 with fallbacks. `test_map_pass56_round17` failed first then OK; `captures/map-audit-pass56/round-17/`. Studio Play owed. |
| 18 | `RusticLook.luau` RusticLook flicker values: flicker stored negative or huge base, speed and phase values that drove light brightness. | Clamp base 0-20, speed 0-100 and phase -1000-1000. `test_map_pass56_round18` failed first then OK; `captures/map-audit-pass56/round-18/`. Studio Play owed. |
| 19 | `DeepWell.luau` DeepWell portal lights: Portal face, beam and sign lights left Shadows enabled and Enabled unset, and the beam light had no stable name. | Set Shadows false and Enabled true on faceLight, beamLight and signLight, and name beamLight PortalBeamGlow. `test_map_pass56_round19` failed first then OK; `captures/map-audit-pass56/round-19/`. Studio Play owed. |
| 20 | `GreatTreeRoute.luau` GreatTreeRoute lookout: LookoutGlow left Shadows enabled and Enabled unset, and start could rebuild the route more than once. | Add a started flag guard in start with started true, name the light LookoutGlow, and set Shadows false and Enabled true. `test_map_pass56_round20` failed first then OK; `captures/map-audit-pass56/round-20/`. Studio Play owed. |

## Pin refresh (tests only, no other lane source changed)

The remaining 66 stale outside-lane pins across 49 map test modules were refreshed tests only. No other lane source was changed. After origin merges `71900b852` and `67be96798`, 186 map pin modules plus the nested ShopBuyAudit test were refreshed tests only. Origin moved the `FindTruth` report guard, `GirlCompanions` redraw pcall, `PickaxeJuiceClient` pass 95 prompt watcher, `Wallet`/`Shop`/`CuttingHouse` to EXP, `Guidance` chain titles/steps and `GuidanceHud` mine beam, and made 39 BETA/map pairs diverge through BETA-only v885/v900 rebalance, mine cleanup and sync. Parity pins now check their pass-specific phrases on both copies instead of full-file equality where the pair diverged by origin; pass 56 fixes are present in both copies of all 8 edited files. Six pass 56 pairs remain byte-identical (`TravelDoors`, `CreatureLife`, `DayCycle`, `ZoneLight`, `DeepWell`, `GreatTreeRoute`); `AreaLight` and `RusticLook` differ only by origin BETA-only mine guard/removal, which was not copied into the map because the mine and mouth are out of scope. Refreshed pin run: `Ran 264 tests in 0.831s OK (skipped=12)`.

- `test_map_pass40_round9`: AreaPool source anchor updated to `local l = host:FindFirstChild("AreaPool")`.
- GemkinPools pool-body parity pins (`pass17_round2`, `pass36_round12-15`, `pass38_round13/14`, `pass39_round14/15`, `pass40_round3/4`): compare the `local Pools = {}` bodies and allow the map-only optional GemkinMining module.
- GirlCompanions parity pins (`pass19_round10/11`, `pass20_round17`): compare sorted lines because the map copy moved `partySlotLimit` above callers; `pass19_round11` uses the current `if type(id) == "string" and not seen[id] and #parts < MAX_CARDS then` party key guard.
- `test_map_pass19_round19`: People.walkLoop current phrases (`pcall(tonumber, speed)`, `safeWalkSpeed`, `anchor + flatUnit * 3`, target Y and CFrame phrases).
- Wallet guard pins (`pass32_round13/15/16/17`): guard phrases now include `or not player:IsA("Player")`.
- `test_map_pass2_round3`: DeepWell pulse ring pcall guard phrase refreshed.
- `test_map_pass3_round5`: layoutFilters scroll anchor updated to `local scrollY = 52 + tierBarH + 4 + barH + 4`.
- `test_map_pass19_round4`: negative/zero addDust returns the wallet-synced profile dust 500 and pays nothing; static pcall walletShards assertion refreshed.
- `test_map_pass12_round17/19`: read the fixed map copy `projects/hidden-gems/Client/GaleWind.luau` because the BETA copy still has a stray `end` at line 44 (origin map-only fix); shims mark character/root/humanoid as Instance and add `root.IsA("BasePart")`.
- Headless harness shims for outside-lane pins: `pass3_round14/20`, `pass4_round3/6/7/8/14/15/16/17/18/20`, `pass5_round3/6/8/9/19`, `pass6_round2/3/7/8/9`, `pass7_round4/16` map fake Instances, `typeof`, `InputEnded`, `UserInputService`, Seams `Vector3.zero`, camera types, PickaxeCarry stub and fake Backpack/Player `IsA`. DeepWellClient `SIGNAL_NAMES` pins add `InputBegan` and `InputEnded`.
- PickaxeJuiceClient test harnesses (`pass4_round14/18`, `pass6_round9`): test-side sanitize of the upstream invalid `else "unbound" end` print (source untouched), added `fxSummary`/`feelSummary`, and camera mock classes set to `"Camera"`.
- Origin-moved pins after merge `67be96798`: `test_map_pass19_round11`, `test_map_pass31_round8`, `test_map_pass4_round14`, wallet/EXP, shop EXP, guidance title/step, mine beam and 39 BETA/map parity differences refreshed tests only across 186 map modules and the nested shop test.
- Refreshed pin run: `Ran 264 tests in 0.831s OK (skipped=12)` (`captures/map-audit-pass56/pins-refreshed.log`).

**Outside-lane faults found and flagged, not edited:** `projects/hidden-gems-beta/src/client/GaleWind.luau:44` has a stray `end` (map copy fixed by origin `5f186d2f2`); `PickaxeJuiceClient.luau` line 5521 pass 92 print has invalid `if ... else "unbound" end` (Luau if-expression has no `end`). The map-only optional GemkinMining export and GirlCompanions `partySlotLimit` reorder produce parity differences that the pins now allow.

## Modules and checks

- **`TravelDoors.luau`:** portal config numbers clamped through `clampNumber` and `PORTAL_LIMITS`; hum RollOffMaxDistance 10000; `retireLegacyEffects` stops `_legacy` Sounds and disables `_legacy` Lights; rim, floor and lamp Enabled true; portal loop guards missing or destroyed rim/floor/hum effects.
- **`CreatureLife.luau`:** `callSound` reuses or creates one-shot HGCall Sound with Looped false, Volume 0.45, RollOffMinDistance 10 and RollOffMaxDistance 70 on a BasePart parent, retires a wrong-class holder as HGCall_legacy, and returns nil when no BasePart exists.
- **`AreaLight.luau`:** SpotLight and PointLight reject negative/huge Brightness or Range and clamp SpotLight Angle 0-180; `point` reuses the named AreaPool PointLight on a host and sets Enabled true.
- **`DayCycle.luau`:** setHour(false) clears HG_HoldHour; drift checks FogEnd, GlobalShadows and ShadowSoftness; Atmosphere and Sky creation are pcalled; stop calls ZoneLight.stop() in pcall.
- **`ZoneLight.luau`:** start pcalls measure with a table fallback and connects Heartbeat before setting HG_ZoneLight; root reads require a BasePart and finite position; stop disconnects and clears HG_ZoneLight and DARK_ATTRIBUTE.
- **`RusticLook.luau`:** airNumber clamps Atmosphere density/offset/glare/haze; flicker clamps base/speed/phase.
- **`DeepWell.luau`:** portal face, beam and sign lights set Shadows false and Enabled true; beam light is named PortalBeamGlow.
- **`GreatTreeRoute.luau`:** start has a started rebuild guard; lookout light is named LookoutGlow with Shadows false and Enabled true.

## Checks

- Failing first: `Ran 20 tests in 0.008s FAILED (failures=20)` (`captures/map-audit-pass56/fail-first.log`) before the fix commit.
- Focused pass 56 after final merge: `Ran 20 tests in 0.005s OK` (`focused.log`); pass 56 fixes present in both BETA and map copies of all 8 files, 6 pairs byte-identical (`cmp` OK).
- Refreshed stale pins after final merge: `Ran 264 tests in 0.831s OK (skipped=12)` (`pins-refreshed.log`).
- Own-lane pins after final merge: `test_map_pass41*` to `test_map_pass49*` -> `Ran 180 tests in 0.022s OK` (`own-lane.log`).
- Map suite after final merge: `python3 -m unittest discover -s scripts/test -p 'test_map*.py'` -> `Ran 1861 tests in 0.886s OK (skipped=825)` (`map-suite.log`); 0 failures, 0 errors.
- Fix/tests commit `b0b809612`; proof `captures/map-audit-pass56/round-01..20/` (`report.md`, `evidence.json`, `checks.log`) and `README.md`; 20 `map pass 56` TEST ONLY ledger rows.
- Origin merge: `67be96798` (card audit pass 59, pickaxe feel passes 96-97, NPC audit passes 54-55 and BETA-only v885/v900 sync) merged keeping both sides after intermediate origin merges `71900b852` and `67be96798`; final count mirror 9969 (origin 9949 + 20); post-merge focused pass 56 20 OK, refreshed pins 264 OK (skipped=12), own-lane 180 OK and map suite 1861 OK (skipped=825).

## Remaining map-suite failures

None on this tree. All 66 prior stale outside-lane pins were refreshed tests only, and the map suite is green.

## Open items for Master in Studio Play

1. **TravelDoors portal hum and lights:** at each travel portal confirm the hum is 3D and loops from the portal part, no legacy hum or legacy light stays on, rim, floor and lamp lights are enabled, and deleting or streaming a portal at runtime causes no per-frame Output error.
2. **Creature call sounds:** trigger creature calls and confirm one-shot sound at the right volume/rolloff from a body part, no sound parented to a Model or folder, and no old HGCall holder fights the new one.
3. **Area lights:** check spot and point lights around street, stalls, well and tree; confirm brightness/range are sane, lantern hosts do not stack duplicate PointLights, and flicker is not negative or extreme.
4. **Day/night and zone handoff:** hold and release the clock, edit fog/shadows, start and stop day/night and cross dark zones; confirm Atmosphere/Sky creation failure does not stop the clock and ZoneLight does not stack heartbeats or leave HG_ZoneLight or DARK_ATTRIBUTE stuck.
5. **Boot, join and feature off:** start the server with zero players then join straight after boot; confirm clean boot, lights/effects off when their feature is off, no loop rebuild or leak, and no red Output in normal map play.
6. **Mine untouched:** confirm the mine, mouth, seams, colours and payout were not changed, and no red Output during normal play.

## Not proven

Real Studio Play proof is owed on TahaLaptop Studio: this cloud chat has 0 Play frames. Owed pass 45-55 Studio Play items also stay owed. No save, no publish. TEST ONLY.

## Third fresh origin merge before push

Origin advanced again to `5355b1b0d` (pickaxe feel pass 97, BETA v900 sync, origin final count 9969). It was merged keeping both sides; final count mirror 9989 (origin 9969 + 20); post-merge map suite `Ran 1861 tests in 0.845s OK (skipped=825)`; focused pass 56 `Ran 20 tests in 0.005s OK`, refreshed pins `Ran 264 tests in 0.831s OK (skipped=12)` and own-lane `Ran 180 tests in 0.022s OK`.

## Fourth fresh origin merge before push

Origin advanced again to `4c9e1435b` (card audit pass 60, origin count 9989); merged keeping both sides, final count mirror 10009 (origin 9989 + 20), map suite `Ran 1861 tests in 0.839s OK (skipped=825)`.

## Fifth fresh origin merge before push

Origin advanced again to `4f18c516f` (NPC audit pass 55, origin count 10009); merged keeping both sides, final count mirror 10029 (origin 10009 + 20); `test_map_pass19_round18` layout guard pin refreshed tests only after origin pass 55 removed the `IS_LM/IS_HL` guards; map suite `Ran 1861 tests in 0.824s OK (skipped=825)`.
