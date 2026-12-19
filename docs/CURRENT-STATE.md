## Update 2026-12-19 00:20 CST (Saturday) (BUCK) - pickaxe feel pass 86 closed (TEST ONLY)

- **Pass 86 closed:** fix commit `c6f5bb8f6`; screen layer order, respawn lifetime, disabled GUI quiet behavior and pool reuse in `PickaxeJuiceClient.luau` only. `PickaxeCarry.luau`, `PickaxeJuice.luau` untouched; pass 85 and earlier values kept.
- **Checks:** 20 new tests OK (`Ran 20 tests in 0.026s OK`, failed first 11 failures and 9 errors); focused pickaxe `Ran 2041 tests in 1.569s OK (skipped=227)`; movement `Ran 65 tests in 0.274s OK (skipped=1)`; count mirror 9309; proof `captures/pickaxe-feel-pass86/`; doc `docs/PICKAXE-FEEL-PASS86.md`; TEST ONLY, 0 Studio Play frames, no save, no publish.
- **Owed:** phone and Studio Play check on TahaLaptop and owner's phone; open owner calls stay. Earlier sections below stay as written.

## Update 2026-12-19 00:09 CST (Saturday) (BUCK) - pickaxe feel pass 85 closed (TEST ONLY)

- **Pass 85 closed:** fix commit `157a7775b`; panel wrapper hardening, number keep and token cancel, pixel spread and safe zones, ore hit 1 and stat-rule match in `PickaxeJuiceClient.luau` only. `PickaxeCarry.luau` and `PickaxeJuice.luau` untouched; pass 84 and earlier values kept.
- **Checks:** 20 new tests OK (`Ran 20 tests in 0.030s OK`, failed first 13 failures and 7 errors); focused pickaxe `Ran 2021 tests in 1.652s OK (skipped=227)`; movement `Ran 65 tests in 0.356s OK`; count mirror 9289 before merge, 9289 final on the merged tree; proof `captures/pickaxe-feel-pass85/`; doc `docs/PICKAXE-FEEL-PASS85.md`; TEST ONLY, 0 Studio Play frames, no save, no publish.
- **Owed:** phone and Studio Play check on TahaLaptop and owner's phone; open owner calls stay. Earlier sections below stay as written.
## Update 2026-12-18 23:58 CST (Friday) (BUCK) - NPC audit pass 49 closed on the repo side: 20 fresh TEST ONLY dialogue, paging, Guidance and phone talk rounds, focused 20 OK, all NPC 992 OK (skipped=172), 0 Play frames

- **Pass 49 closed (TEST ONLY).** `docs/NPC-AUDIT-PASS49.md`; started on `d686ec117`; fix/tests commit `6642cf495`; 20 fresh play-facing rounds (Guidance 8, NpcTalk 4, TownFolk 1, People 1, TalkBox 5, DeepWell 1); stale pins refreshed; all real dialogue walked; origin/main `24e77736b` merged keeping both sides in `1e545fc15`; final count mirror 9289 before merge, 9289 final on the merged tree; 0 Studio Play frames, no save, no publish.
- **Newest NPC pass:** pass 49 closed on the repo side (`docs/NPC-AUDIT-PASS49.md`, fix/tests commit `6642cf495`): live prompt words in Guidance, accepted-step hint kept, save-load retry and empty guide migration, dark tier stash, full dialogue paging with MAX_TOTAL and 12-line People cap, SHARDS/GLIMMER and SUMMON fallback wording, phone prompt tap and tap-inside/outside talk box guards, TalkPages count/clear, CUTTER/GUARD girl roles; focused 20 OK; all NPC 992 OK (skipped=172); pass 48 and earlier guards kept; outfits untouched. TahaLaptop Studio Play check owed.

## Update 2026-12-18 23:56 CST (Friday) (BUCK) - pickaxe feel pass 84 closed (TEST ONLY)

- **Pass 84 closed:** fix commit `da1a99813`; hit number accuracy, spread, cleanup, feedback strength and 320 px placement in `PickaxeJuiceClient.luau` only. `PickaxeCarry.luau` and `PickaxeJuice.luau` untouched; pass 83 and earlier values kept.
- **Checks:** 20 new tests OK (`Ran 20 tests in 0.024s OK`, failed first 14 failures and 6 errors); focused pickaxe `Ran 2001 tests in 1.880s OK (skipped=227)`; movement with base `Ran 65 tests in 0.314s OK`; count mirror 9249 before merge, 9249 final on the merged tree; proof under `captures/pickaxe-feel-pass84/`; doc `docs/PICKAXE-FEEL-PASS84.md`; TEST ONLY, 0 Studio Play frames, no save, no publish.
- **Owed:** phone and Studio Play look on TahaLaptop and the owner's phone; content flags stay open owner calls. Earlier sections below stay as written.
## Update 2026-12-18 23:55 CST (BUCK) - map audit pass 48 closed on the repo side: 20 fresh TEST ONLY non-mine interaction flow fixes for Claim, Cutting House, travel doors, signs and prompt cleanup, focused 20 OK, 0 Play frames

**Pass 48 closed (TEST ONLY).** Pass 48 was claimed on main `2e5c54a4a` after pass 47 landed. Fix/tests commit `6676e5a9d` adds 20 fresh TEST ONLY non-mine rounds in `Claim`, `CuttingHouse`, `TravelDoors` and `Clutter`: Claim collect prompt gated on an online owner and closed on leave, refreshed on every join, restored owned plot prompt/sign fixed, whole-Shard collect threshold, payout rollback on DeepWell failure, Claim_Pending cleared, claim/collect prompt radii 6 and 4; Cutting House prompt line of sight true, safe hold guard, live-character guard, per-player busy guard and Glimmer rollback; TravelDoors failed save and finish clear cooldown, arrival grace and angular stop, prompt distance 6; carved sign front-side Read prompt. All four BETA/map pairs are byte-identical with `cmp`.

**Checks:** failing first `Ran 20 tests in 0.010s FAILED (failures=20)`; focused pass 48 `Ran 20 tests in 0.003s OK`; own-lane pins `test_map_pass41*` to `test_map_pass48*` -> `Ran 160 tests in 0.022s OK`; stale pin refreshed in `test_map_pass39_round12`; map suite `Ran 1701 tests in 0.910s FAILED (failures=66, errors=1, skipped=825)`, all failures and the error pre-existing outside-lane and no pass 41-48 or edited-module failure; count mirror 9189; proof ledger clean; queue_check `QUEUE OK`. TEST ONLY, 0 Studio Play frames, no Studio writes, no save, no publish; `SAVE-LOCK.md`, Boofy's 13 read-only files, protected `Pickaxe.luau`, `Tools.luau`, HUD/lighting, movement, mine/mouth/seams/colours/payout and other lanes' files untouched.

**Artifacts:** `docs/MAP-AUDIT-PASS48.md`; `captures/map-audit-pass48/round-01..20/` with `report.md`, `evidence.json`, `checks.log`, plus README, fail-first, focused, own-lane and map-suite logs; 20 `map pass 48` TEST ONLY ledger rows; Central-time `FROM: BUCK` claim and close headings; handoff, where-we-are, current-state and queue updated. **Owed:** one real Studio Play proof on TahaLaptop from `docs/MAP-AUDIT-PASS48.md` items 1-5 (0 Play frames here), plus owed pass 45, pass 46 and pass 47 Studio Play items.

**Merge:** origin/main `52ac9c6f3` (card audit pass 49, pickaxe feel pass 83) merged keeping both sides in `01849d94f`; final count mirror 9229; after merge focused pass 48 `Ran 20 tests in 0.004s OK`, own-lane pins `Ran 160 tests in 0.028s OK`, map suite `Ran 1701 tests in 1.091s FAILED (failures=66, errors=1, skipped=825)` all pre-existing outside-lane, proof ledger clean, `QUEUE OK`.

## Update 2026-12-18 23:45 CST (BUCK) - card audit pass 49 closed on the repo side: 20 fresh TEST ONLY phone-readability rounds (face/detail sizes at 320-430 px, contrast, growing numbers, rank badge, long single words), focused 20 OK, card suite 1118 OK (skipped=34), 0 Play frames

- **Pass 49 closed (TEST ONLY), pass 48 and earlier passes kept intact.** `docs/CARD-AUDIT-PASS49.md`: main checked at `cd4138b71`; fix/tests commit `17f97bb46`. 20 fresh fail-first phone-readability rounds: `CardArt.LINE_SIZE` 12 -> 14 (face grid 12.91 -> 15.06 px at 320, 20.89 px at 430; detail labels 14 px); face rarity/ability/stats rows rebalanced inside the 128 x 84 DATA window (rarity `10,35,84,15`, ability `10,52,108,15`, stats `10,67,108,15`, 2 px slack) within pass 43 limits; face fit fallbacks 11/10 removed; facts no longer TextScaled and compact `Family  -  Role  -  Rarity` (longest 205.2 px at 14 px inside 219.76 px at 320); bond/heritage detail boxes 14.28/14.56 px at 320; `descriptionMetrics` keeps 14 px; not-met veil 0.35 with PAPER tag/where; heritage tint 0.72 (worst trim 5.70:1); rank 10 px fallback removed; new `CardArt.fitFaceText` fills UTF-8-safe long single words by width with `...` for 84/108/84/219 px rows. 3-digit level/bond, 100% bond and 4-digit count clamp checked. Both edited card pairs byte-identical (`CardArt.luau` only).
- **Checks:** failing first `Ran 20 tests in 0.008s` `FAILED (failures=20)`; focused pass 49 `Ran 20 tests in 0.008s` `OK`; card suite `Ran 1118 tests` `OK (skipped=34)`; count mirror 9249 before merge, 9249 final on the merged tree on merged tree; proof ledger clean; `queue_check.py` `QUEUE OK`; 20 `card audit pass 49` TEST ONLY ledger rows; proof `captures/card-audit-pass49/round-01..20/`. Origin/main `2e5c54a4a` (map audit pass 47, card audit pass 48 second merge, NPC audit pass 48, pickaxe feel pass 82) merged keeping both sides in `5e2ac8496`; final count mirror 9189. Then origin/main `fd1cda454` (pickaxe feel pass 83) merged keeping both sides in `53b9d9116`; final count mirror 9249 before merge, 9249 final on the merged tree.
- **Owed / next:** TahaLaptop Studio Play check of `docs/CARD-AUDIT-PASS49.md` items 1-6; TEST ONLY, 0 Studio Play frames, no Studio writes, no save, no publish; SAVE-LOCK, Boofy's 13 read-only files, protected `Pickaxe.luau`, `Tools.luau`, movement and mine untouched.

## Update 2026-12-18 23:42 CST (Friday) (BUCK) - pickaxe feel pass 83 closed (TEST ONLY)

- **Pass 83 closed:** fix commit `a4418d2c5`; phone edge pass: touch-only phone threshold, shared `HG_PickCarryPhone` in Juice, latched `st.phone` through an active swing, per-hit number floor, `PHONE_LAYOUT` record, touch memory second finger / focus loss / lost touch / end outside screen / drag-to-tap, smooth rotation re-rest. `PickaxeJuice.luau` untouched; pass 82 and earlier values kept; stale pass 82 threshold tests refreshed.
- **Checks:** 20 new tests OK (`Ran 20 tests in 0.024s OK`, failed first 15 failures and 5 errors); focused pickaxe `Ran 1981 tests in 1.675s OK (skipped=227)`; movement with base `Ran 65 tests in 0.279s OK`; count mirror 9189 before merge, 9189 final on the merged tree; proof under `captures/pickaxe-feel-pass83/`; doc `docs/PICKAXE-FEEL-PASS83.md`; TEST ONLY, 0 Studio Play frames, no save, no publish.
- **Owed:** phone and Studio Play look on TahaLaptop and the owner's phone; content flags stay open owner calls. Earlier sections below stay as written.

## Update 2026-12-18 23:27 CST (Friday) (BUCK) - pickaxe feel pass 82 closed (TEST ONLY)
## Update 2026-12-18 23:41 CST (BUCK) - map audit pass 47 closed on the repo side: 20 fresh TEST ONLY non-mine guard, head clearance, jump-stuck, travel door and fall recovery fixes, focused 20 OK, 0 Play frames

**Pass 47 closed (TEST ONLY).** Pass 47 was claimed on main `b594903fa` after pass 46 landed. Fix/tests commit `1a75f7633` adds 20 fresh TEST ONLY non-mine rounds in `RusticFinish`, `RusticLook`, `GreatTreeRoute`, `FallSave`, `TravelDoors` and `Claim`: non-colliding low deck roofs and hollow lintel; clear 10-tall guards on RusticLook decks and stairs, Great Tree deck closed edges and lane sides, bridges and flights; FallSave `safeCfAt` rejects overhead roofs and named safe spots added for terrace, rope bridge, far landing, first and second tree deck, bough deck, hollow and lookout; TravelDoors `floorAt` overlap floor probe for doors, spill and arrival, and arrival refuses to move without a floor; Claim scan rays respect collision. Five BETA/map pairs are byte-identical with `cmp`; `FallSave` map copy carries its own guards and got the same fixes in both trees.

**Checks:** failing first `Ran 20 tests in 0.007s FAILED (failures=20)`; focused pass 47 `Ran 20 tests in 0.003s OK`; own-lane pins `test_map_pass41*` to `test_map_pass47*` -> `Ran 140 tests in 0.018s OK`; stale pins refreshed in `test_map_pass45_round01/02/03/05/10`, `test_map_pass46_round02`, `test_map_pass28_round06` and `test_map_pass3_round7`; map suite `Ran 1681 tests in 0.829s FAILED (failures=66, errors=1, skipped=825)`, all failures and the error pre-existing outside-lane and no pass 41-47 or edited-module failure; count mirror 9129; proof ledger clean; queue_check `QUEUE OK`. TEST ONLY, 0 Studio Play frames, no Studio writes, no save, no publish; `SAVE-LOCK.md`, Boofy's 13 read-only files, protected `Pickaxe.luau`, `Tools.luau`, HUD/lighting, movement, mine/mouth/seams/colours/payout and other lanes' files untouched.

**Artifacts:** `docs/MAP-AUDIT-PASS47.md`; `captures/map-audit-pass47/round-01..20/` with `report.md`, `evidence.json`, `checks.log`, plus README, fail-first, focused, own-lane and map-suite logs; 20 `map pass 47` TEST ONLY ledger rows; Central-time `FROM: BUCK` claim and close headings; handoff, where-we-are, current-state and queue updated. **Owed:** one real Studio Play proof on TahaLaptop from `docs/MAP-AUDIT-PASS47.md` items 1-5 (0 Play frames here), plus owed pass 45 and pass 46 Studio Play items.
**Merge:** origin/main `d686ec117` (card audit pass 48, NPC audit pass 48, pickaxe feel pass 82) merged keeping both sides in `b4c09091a`; final count mirror 9189; after merge focused pass 47 `Ran 20 tests in 0.004s OK`, own-lane pins `Ran 140 tests in 0.019s OK`, map suite `Ran 1681 tests in 0.762s FAILED (failures=66, errors=1, skipped=825)` all pre-existing outside-lane, proof ledger clean, `QUEUE OK`.

## Update 2026-12-18 23:20 CST (Friday) (BUCK) - NPC audit pass 48 closed on the repo side: 20 fresh TEST ONLY guidance and talk-flow rounds, focused 20 OK, all NPC 972 OK (skipped=172), 0 Play frames

- **Pass 48 closed (TEST ONLY).** `docs/NPC-AUDIT-PASS48.md`; started on `6e9efe5ec`; fix/tests commit `6d6ab1dae`; origin/main `b594903fa` merged in `da4e43daa` and `883a81845` in `16abc9bc1` keeping both sides; 20 fresh play-facing rounds (Guidance 11, NpcTalk 5, TalkBox 4); final merged count mirror 9189 before merge, 9189 final on the merged tree; 0 Studio Play frames, no save, no publish.
- **Newest NPC pass:** pass 48 closed on the repo side (`docs/NPC-AUDIT-PASS48.md`, fix/tests commit `6d6ab1dae`): named-NPC guidance hints with live name/target/direction and talk-completion clearing, NpcTalk hooks on all close/switch/reset routes, TalkBox panel refusal for collection/card detail and second-talk page reset; focused 20 OK; all NPC 972 OK (skipped=172); BETA/map NpcTalk and TalkBox byte-identical; pass 47 and pass 27-46 guards kept; outfits untouched. TahaLaptop Studio Play check owed; no NPC pass 49 started.

## Update 2026-12-18 23:15 CST (Friday) (BUCK) - map audit pass 46 closed on the repo side: 20 fresh TEST ONLY non-mine edge and boundary fixes in town, terrace and paths, focused 20 OK, 0 Play frames

**Pass 46 closed (TEST ONLY).** Pass 46 was claimed on main `ead809ae6` after pass 45 landed. Fix/tests commit `ec943d64d` adds 20 fresh TEST ONLY non-mine edge and boundary rounds in `RusticLook`, `RusticFinish`, `RouteScan`, `HoleGrid`, `Claim`, `CuttingHouse`, `ServerGuard`, `FallSave`, `TravelDoors` and `Clutter`: transparent collidable guards on closed terrace and landing deck Z edges and stair sides; roof posts and rail returns kept inside decks; non-colliding plank ends; two-pass RouteScan fill share and 4-stud RouteScan/HoleGrid slabs; collision on Claim plot/claim/collect pads and fence rails with corner footprint checks; colliding CuttingHouse plinth and two-sided board sign; ServerGuard keeps watching for late falls and returns to the measured spawn floor; FallSave remembers ground and named safe spots with overlap columns; TravelDoors spill disc sits on the measured approach floor; the carved sign moved off the plaza-to-climb junction with a new corridor and non-colliding post and board. Seven BETA/map pairs are byte-identical with `cmp`; `HoleGrid`, `ServerGuard` and `FallSave` map copies already carry map-place-only guards and got the same fixes in both trees.

**Checks:** failing first `Ran 20 tests in 0.006s FAILED (failures=20)`; focused pass 46 `Ran 20 tests in 0.003s OK`; own-lane pins `test_map_pass41*` to `test_map_pass46*` -> `Ran 120 tests in 0.015s OK`; stale pin refreshed in `test_map_pass43_round04`; map suite `Ran 1661 tests in 0.890s FAILED (failures=66, errors=1, skipped=825)`, all failures and the error pre-existing outside-lane and no pass 41-46 or edited-module failure; count mirror 9009 before the origin merge; proof ledger clean; queue_check `QUEUE OK`. TEST ONLY, 0 Studio Play frames, no Studio writes, no save, no publish; `SAVE-LOCK.md`, Boofy's 13 read-only files, protected `Pickaxe.luau`, `Tools.luau`, HUD/lighting, movement, mine/mouth/seams/colours/payout and other lanes' files untouched.

**Merge:** origin/main `7a8090507` (card audit pass 47, NPC audit pass 47, pickaxe feel pass 80, audit parity port) merged keeping both sides in `94fe0c867`; final count mirror 9069; after merge focused pass 46 `Ran 20 tests OK`, own-lane pins `Ran 120 tests OK`, map suite `Ran 1661 tests FAILED (failures=66, errors=1, skipped=825)` all pre-existing outside-lane, proof ledger clean, `QUEUE OK`.

**Final merge:** origin/main `cd4138b71` (card audit pass 48, pickaxe feel pass 81) merged keeping both sides in `f8eea5ee0`; final count mirror 9109; after both merges focused pass 46 `Ran 20 tests OK`, own-lane pins `Ran 120 tests OK`, map suite `Ran 1661 tests FAILED (failures=66, errors=1, skipped=825)` all pre-existing outside-lane, proof ledger clean, `QUEUE OK`.

**Artifacts:** `docs/MAP-AUDIT-PASS46.md`; `captures/map-audit-pass46/round-01..20/` with `report.md`, `evidence.json`, `checks.log`, plus README, failing-first, focused, own-pin, map-suite and count logs; 20 `map pass 46` TEST ONLY ledger rows; Central-time `FROM: BUCK` claim and close headings; handoff, where-we-are, current-state and queue updated. **Owed:** one real Studio Play proof on TahaLaptop from `docs/MAP-AUDIT-PASS46.md` items 1-5 (0 Play frames here); map pass 47 next free if briefed.## Update 2026-12-18 23:27 CST (Friday) (BUCK) - pickaxe feel pass 82 closed (TEST ONLY)

- **Pass 82 closed:** fix commit `1e4e0da9c`; phone touch pass: Carry and Juice `phoneNow()` small touch viewport detection, Carry compact shoulder rest with `HG_PickCarryPhone`, Juice phone hit number floor, slash arc radius/thickness floor, flash transparency/tint/scale caps, hit bar width/height caps, touch drag handlers clear swing arming and frame memory, `swingSlash` and watcher return on drag, touch end, clearLook, release and spawn clear drag memory. `PickaxeJuice.luau` untouched; pass 81 and earlier values kept.
- **Outside-lane faults documented:** `MineLifeClient.luau` touch release path, panel opened between touch begin and release, hidden first tap after panel close and HUD panel input live in read-only files; not edited.
- **Checks:** 20 new tests OK (`Ran 20 tests in 0.053s OK`, failed first 18 failures and 2 errors); focused pickaxe `Ran 1961 tests in 3.519s OK (skipped=227)`; movement with base `Ran 65 tests in 0.703s OK`; count mirror 9089; proof under `captures/pickaxe-feel-pass82/`; doc `docs/PICKAXE-FEEL-PASS82.md`; TEST ONLY, 0 Studio Play frames, no save, no publish.
- **Owed:** phone and Studio Play look on TahaLaptop and the owner's phone; content flags (shared CC0 tier silhouette, flat Slate contrast, thin edge) stay open owner calls. Earlier sections below stay as written.

## Update 2026-12-18 23:15 CST (Friday) (BUCK) - map audit pass 46 closed on the repo side: 20 fresh TEST ONLY non-mine edge and boundary fixes in town, terrace and paths, focused 20 OK, 0 Play frames

**Pass 46 closed (TEST ONLY).** Pass 46 was claimed on main `ead809ae6` after pass 45 landed. Fix/tests commit `ec943d64d` adds 20 fresh TEST ONLY non-mine edge and boundary rounds in `RusticLook`, `RusticFinish`, `RouteScan`, `HoleGrid`, `Claim`, `CuttingHouse`, `ServerGuard`, `FallSave`, `TravelDoors` and `Clutter`: transparent collidable guards on closed terrace and landing deck Z edges and stair sides; roof posts and rail returns kept inside decks; non-colliding plank ends; two-pass RouteScan fill share and 4-stud RouteScan/HoleGrid slabs; collision on Claim plot/claim/collect pads and fence rails with corner footprint checks; colliding CuttingHouse plinth and two-sided board sign; ServerGuard keeps watching for late falls and returns to the measured spawn floor; FallSave remembers ground and named safe spots with overlap columns; TravelDoors spill disc sits on the measured approach floor; the carved sign moved off the plaza-to-climb junction with a new corridor and non-colliding post and board. Seven BETA/map pairs are byte-identical with `cmp`; `HoleGrid`, `ServerGuard` and `FallSave` map copies already carry map-place-only guards and got the same fixes in both trees.

**Checks:** failing first `Ran 20 tests in 0.006s FAILED (failures=20)`; focused pass 46 `Ran 20 tests in 0.003s OK`; own-lane pins `test_map_pass41*` to `test_map_pass46*` -> `Ran 120 tests in 0.015s OK`; stale pin refreshed in `test_map_pass43_round04`; map suite `Ran 1661 tests in 0.890s FAILED (failures=66, errors=1, skipped=825)`, all failures and the error pre-existing outside-lane and no pass 41-46 or edited-module failure; count mirror 9009 before the origin merge; proof ledger clean; queue_check `QUEUE OK`. TEST ONLY, 0 Studio Play frames, no Studio writes, no save, no publish; `SAVE-LOCK.md`, Boofy's 13 read-only files, protected `Pickaxe.luau`, `Tools.luau`, HUD/lighting, movement, mine/mouth/seams/colours/payout and other lanes' files untouched.

**Merge:** origin/main `7a8090507` (card audit pass 47, NPC audit pass 47, pickaxe feel pass 80, audit parity port) merged keeping both sides in `94fe0c867`; final count mirror 9069; after merge focused pass 46 `Ran 20 tests OK`, own-lane pins `Ran 120 tests OK`, map suite `Ran 1661 tests FAILED (failures=66, errors=1, skipped=825)` all pre-existing outside-lane, proof ledger clean, `QUEUE OK`.

**Final merge:** origin/main `cd4138b71` (card audit pass 48, pickaxe feel pass 81) merged keeping both sides in `f8eea5ee0`; final count mirror 9109; after both merges focused pass 46 `Ran 20 tests OK`, own-lane pins `Ran 120 tests OK`, map suite `Ran 1661 tests FAILED (failures=66, errors=1, skipped=825)` all pre-existing outside-lane, proof ledger clean, `QUEUE OK`.

**Artifacts:** `docs/MAP-AUDIT-PASS46.md`; `captures/map-audit-pass46/round-01..20/` with `report.md`, `evidence.json`, `checks.log`, plus README, failing-first, focused, own-pin, map-suite and count logs; 20 `map pass 46` TEST ONLY ledger rows; Central-time `FROM: BUCK` claim and close headings; handoff, where-we-are, current-state and queue updated. **Owed:** one real Studio Play proof on TahaLaptop from `docs/MAP-AUDIT-PASS46.md` items 1-5 (0 Play frames here); map pass 47 next free if briefed.## Update 2026-12-18 23:02 CST (Friday) (BUCK) - NPC audit pass 47 closed on the repo side: 20 fresh TEST ONLY facing, motion, prompt and display copy rounds, focused 20 OK, all NPC 952 OK (skipped=172), 0 Play frames## Card audit pass 48 (repo side, TEST ONLY, 2026-12-19 23:15 CST)

Card audit pass 48 closed on main `2afe2ff9c`; fix/tests commit `e4b8642a4`. 20 fresh TEST ONLY rounds check all 43 girls against `Roster.luau`: card rank letters now match `Roster.rank` (Prism S, Radiant A, Lustrous B, Polished C, Rough D) on face badge, Rank attribute, detail page rank letter and server state; floating companion draws merge `CardArt.byId[girl.id]` roster fallback so crest/colours are not missing; text helpers cut by UTF-8 character preserving apostrophes, dashes, accents and double spaces. Names, roles, rarity, family, stats, face ability head, full detail ability, tier order (2/4/7/12/18 = 43), `X / 43 met`, fallback plate and canonical art path checked for all 43 rows; no missing fields. Failing first 20 tests then 20 OK; card suite 1098 OK (skipped=34); count mirror 9089 on merged tree; two edited BETA/map pairs byte-identical; 20 card audit pass 48 TEST ONLY ledger rows; proof captures/card-audit-pass48/; doc CARD-AUDIT-PASS48.md.
Origin/main `e6e3449c4` (pickaxe feel pass 81, NPC audit pass 47, audit parity port) merged keeping both sides; final count mirror 9089.
TEST ONLY, 0 Studio Play frames, no Studio writes, no save, no publish; SAVE-LOCK, Boofy's 13 read-only files, protected Pickaxe.luau, Tools.luau, movement and mine untouched; TahaLaptop Studio Play check of pass 48 checklist owed.
## Update 2026-12-18 23:14 CST (Friday) (BUCK) - pickaxe feel pass 81 closed (TEST ONLY)

- **Pass 81 closed:** fix commit `310aba9d5`; timing feel between click, swing and hit: Carry teleport and swing cancel clear cancel fields and send `HG_PickSwingReset`, idle stage reports one, attach starts stage one, reset sends `HG_PickSwingReset`; Juice shares `swingFrameNow`, keeps `impactFrame` and `slashFrame`, fallback slash sets `swingSlashDone`, watcher arcs once only on active combo with prior frame, ignores idle frames, long gap with early frame counts fresh, reset watcher, idle phase, spawn and release clear timing memory. `PickaxeJuice.luau` untouched; pass 80 and earlier values kept.
- **Checks:** 20 new tests OK (`Ran 20 tests in 0.025s OK`, failed first 17 failures and 3 errors); focused pickaxe `Ran 1941 tests in 1.363s OK (skipped=227)`; movement with base `Ran 65 tests in 0.282s OK`; count mirror 9029; proof under `captures/pickaxe-feel-pass81/`; doc `docs/PICKAXE-FEEL-PASS81.md`; TEST ONLY, 0 Studio Play frames, no save, no publish.
- **Owed:** live Play look on TahaLaptop; content flags (shared CC0 tier silhouette, flat Slate contrast, thin edge) stay open owner calls. Earlier sections below stay as written.

## Update 2026-12-18 23:02 CST (Friday) (BUCK) - NPC audit pass 47 closed on the repo side: 20 fresh TEST ONLY facing, motion, prompt and display copy rounds, focused 20 OK, all NPC 952 OK (skipped=172), 0 Play frames
- **Pass 47 closed (TEST ONLY).** `docs/NPC-AUDIT-PASS47.md`; started on `0fd814a65`; fix/tests commit `687bf0041`; origin/main `ab6301762` merged keeping both sides in `eacfe9a85`; 20 fresh play-facing rounds (NpcTalk 6, People 10, TownFolk 2, DeepWell 2); final count mirror 9029; 0 Studio Play frames, no save, no publish.
- **Newest NPC pass:** pass 47 closed on the repo side (`docs/NPC-AUDIT-PASS47.md`, fix/tests commit `687bf0041`, merge `eacfe9a85` with origin pickaxe passes 79-80, map pass 45 and card pass 46 kept): focused 20 OK; all NPC 952 OK (skipped=172); BETA/map byte-identical; pass 46 and pass 27-45 guards kept; outfits untouched. TahaLaptop Studio Play check owed; no NPC pass 48 started.

## Card audit pass 47 (repo side, TEST ONLY, 2026-12-19 07:05 CST)

Card audit pass 47 closed on main `4ac420981`; fix/tests commit `7ebb2786f`. 20 fresh TEST ONLY live-session state rounds: meeting a girl updates face, edge, count and detail; party changes re-place cards at 320/1280/1920; bond reveal/level updates face and detail; rejoin/respawn restores saved met and party with B visibility; open detail refreshes stats/bond without closing or losing scroll. Failing first 20 tests then 20 OK; card suite 1078 OK (skipped=34); count mirror 9029 on merged tree; four card pairs byte-identical; 20 card audit pass 47 TEST ONLY ledger rows; proof captures/card-audit-pass47/; doc CARD-AUDIT-PASS47.md.
TEST ONLY, 0 Studio Play frames, no Studio writes, no save, no publish; SAVE-LOCK, Boofy's 13 read-only files, protected Pickaxe.luau, Tools.luau, movement and mine untouched; TahaLaptop Studio Play check of pass 47 checklist owed.
## Update 2026-12-18 22:59 CST (Friday) (BUCK) - pickaxe feel pass 80 closed (TEST ONLY)

- **Pass 80 closed:** fix commit `b66be46fc`; every tier in feel and juice: Carry `TIER_KEYS` and `tierKeyFor` exact match all eight ladder ids with no default or lowercase, `step` reports `HG_PickCarryTier` from the tool key or nil and `clearAttributes` clears it; Juice `tierKeyOf` and `tierKeyInHand` exact match, `pickNow` maps only an exact key, `profileNow` uses the tier's own profile row with a glow check and safe fallback, `swingSlash` stays silent with no arc on a bare hand or unknown tier, `bindTool` prints the exact tier key or unknown, `releaseTool` clears it, ready prints list all eight ids. `PickaxeJuice.luau` untouched; pass 79 and earlier values kept.
- **Checks:** 20 new tests OK (`Ran 20 tests in 0.019s OK`, failed first 16 failures and 2 errors); focused pickaxe `Ran 1921 tests in 1.181s OK (skipped=227)`; movement with base `Ran 65 tests in 0.266s OK`; count mirror 8989 (final merged tree 9009); proof under `captures/pickaxe-feel-pass80/`; doc `docs/PICKAXE-FEEL-PASS80.md`; TEST ONLY, 0 Studio Play frames, no save, no publish.
- **Owed:** live Play look on TahaLaptop; content flags (shared CC0 tier silhouette, flat Slate contrast, thin edge) stay open owner calls. Earlier sections below stay as written.
## Update 2026-12-18 22:50 CST (Friday) (BUCK) - pickaxe feel pass 79 closed (TEST ONLY)

- **Pass 79 closed:** fix commit `578b36def`; tool and tier switching: swaps drop the old tool stray grip and Backpack flags, quick re-equip drops a stale new-tool grip, a late old-tool unequip leaves the active tool and character alone, detach/reset/removal drop stray grips, bind clears old look and break flags, `clearLook` cancels the hit frame tween, a non-pickaxe tool or late removal releases stale juice, a destroyed pickaxe releases once with one `Destroying` connection per tool, initial loop binds only pickaxes. `PickaxeJuice.luau` untouched; pass 78 and earlier values kept.
- **Checks:** 20 new tests OK (`Ran 20 tests in 0.021s OK`, failed first 18 failures and 1 error); focused pickaxe `Ran 1901 tests in 2.766s OK (skipped=227)`; movement with base `Ran 65 tests in 0.522s OK`; count mirror 8929 (final merged tree 9029); proof under `captures/pickaxe-feel-pass79/`; doc `docs/PICKAXE-FEEL-PASS79.md`; TEST ONLY, 0 Studio Play frames, no save, no publish.
- **Owed:** live Play look on TahaLaptop; content flags (shared CC0 tier silhouette, flat Slate contrast, thin edge) stay open owner calls. Earlier sections below stay as written.
## Card audit pass 46 (repo side, TEST ONLY, 2026-12-19 06:10 CST)

Card audit pass 46 closed on main `39931382c`; fix/tests commit `4aef4c547`. 20 fresh TEST ONLY phone-touch rounds: tap buttons above card art, party edge tap opens detail, close touch pads, modal tap sinks, drag guard, elastic scroll stops, tab hit areas and no overlap at 320-430, canonical art paths and safe fallback, tier and family tabs with filtered count. Failing first 20 tests then 20 OK; card suite 1058 OK (skipped=34); count mirror 8949 on merged tree; BETA/map card pairs byte-identical; 20 card audit pass 46 TEST ONLY ledger rows; proof captures/card-audit-pass46/; doc CARD-AUDIT-PASS46.md.
TEST ONLY, 0 Studio Play frames, no Studio writes, no save, no publish; SAVE-LOCK, Boofy's 13 read-only files, protected Pickaxe.luau, Tools.luau, movement and mine untouched; TahaLaptop Studio Play check of pass 46 checklist owed.
## Update 2026-12-18 22:41 CST (Friday) (BUCK) - NPC audit pass 46 closed on the repo side: 20 fresh TEST ONLY play-facing NPC fault rounds, focused 20 OK, all NPC 932 OK (skipped=172), 0 Play frames

- **Pass 46 closed (TEST ONLY).** `docs/NPC-AUDIT-PASS46.md`; started on `f058c631c`; fix/tests commit `35565fdc0`; origin/main `f908df5c3` merged keeping both sides in `2ed1fadc7`; 20 fresh play-facing rounds (TalkBox 5, NpcTalk 5, People 3, TownFolk 4, DeepWell 3); final count mirror 8949; 0 Studio Play frames, no save, no publish.
- **Newest NPC pass:** pass 46 closed on the repo side (`docs/NPC-AUDIT-PASS46.md`, fix/tests commit `35565fdc0`, merge `2ed1fadc7` with origin pickaxe pass 78 and map/card closes kept): focused 20 OK; all NPC 932 OK (skipped=172); BETA/map byte-identical; pass 45 and pass 27-44 guards kept; outfits untouched. TahaLaptop Studio Play check owed; no NPC pass 47 started.

## Update 2026-12-18 22:38 CST (Friday) (BUCK) - pickaxe feel pass 78 closed (TEST ONLY)

- **Pass 78 closed:** fix commit `46180166d`; review of pass 73-77 notes fixed live break cues (flag was cleared before slash and frame), rapid-click swing-start slash reset, tool-left impact clearLook, release break flags, removed character and leaving player cleanup, teleport and seat clear air/fall/land, disabled tool detach with stray grip clear, restore cancel clear, reset Backpack clear. `PickaxeJuice.luau` untouched; pass 73-77 values kept.
- **Checks:** 20 new tests OK (`Ran 20 tests in 0.019s OK`, failed first 14 failures and 4 errors); focused pickaxe `Ran 1881 tests in 1.019s OK (skipped=227)`; movement with base `Ran 65 tests in 0.246s OK`; count mirror 8909; proof under `captures/pickaxe-feel-pass78/`; doc `docs/PICKAXE-FEEL-PASS78.md`; TEST ONLY, 0 Studio Play frames, no save, no publish.
- **Owed:** live Play look on TahaLaptop; content flags (shared CC0 tier silhouette, flat Slate contrast, thin edge) stay open owner calls. Earlier sections below stay as written.

## Update 2026-12-18 22:28 CST (Friday) (BUCK) - pickaxe feel pass 77 closed (TEST ONLY)

- **Pass 77 closed:** fix commit `4cb291eea`; arc side and tilt follow the sweep sign, arc keys must match, lead and tail clamp to the pick head band, fade guards and old arc hide stop ghosts, break frame hold 1.15 and ore bar hold 1.12 read stronger, spawn and respawn re-attach with the tool in hand, mid-jump attach seeds air, clearAttributes clears Blend/HeadUp/IdleRest, cancel clears returnHold, rapid click frame wins over stale done. `PickaxeJuice.luau` untouched; pass 73/74/75/76 values kept.
- **Checks:** 20 new tests OK (`Ran 20 tests in 0.018s OK`, failed first 18 failures and 2 errors); focused pickaxe `Ran 1861 tests in 1.056s OK (skipped=227)`; movement with base `Ran 65 tests in 0.252s OK`; count mirror 8849 (final merged tree 8889); proof under `captures/pickaxe-feel-pass77/`; doc `docs/PICKAXE-FEEL-PASS77.md`; TEST ONLY, 0 Studio Play frames, no save, no publish.
- **Owed:** live Play look on TahaLaptop; content flags (shared CC0 tier silhouette, flat Slate contrast, thin edge) stay open owner calls. Earlier sections below stay as written.

## Card audit pass 45 (repo side, TEST ONLY, 2026-12-19 05:20 CST)

Card audit pass 45 closed on main `af852372a`; fix/tests commit `ce8531822`. 20 fresh TEST ONLY real-data player-view rounds: face name/ability/rarity/stat fit and order with real Roster rows, detail picture/name/stat order and description wrap at 320/1920 with empty fallbacks, companion placement at 320-430/1280/1920 and spawn/respawn anchor/B state, collection count/grid fit/highlight and close/reopen. Failing first 20 tests then 20 OK; card suite 1038 OK (skipped=34); count mirror 8849 (final merged tree 8889) on merged tree; BETA/map card pairs byte-identical; 20 card audit pass 45 TEST ONLY ledger rows; proof captures/card-audit-pass45/; doc CARD-AUDIT-PASS45.md.
TEST ONLY, 0 Studio Play frames, no Studio writes, no save, no publish; SAVE-LOCK, Boofy's 13 read-only files, protected Pickaxe.luau, Tools.luau, movement and mine untouched; TahaLaptop Studio Play check of pass 45 checklist owed.
## Update 2026-12-18 22:13 CST (Friday) (BUCK) - pickaxe feel pass 76 closed (TEST ONLY)

- **Pass 76 closed:** fix commit `07dab79ad`; exact `headUpClamp` keeps Y >= 0.86 after every normalise; blend, axis, clearance, grip and handle X reads guarded; early swing cancel hands weight (0..1) and shoulder wake (0.12 s) back without arm pop; slash token and total-life guards; bar cleanup guard; release cancels the hit frame tween. Pass 73/74/75 values kept.
- **Checks:** 20 new tests OK (`Ran 20 tests in 0.036s OK`, failed first 18 failures and 2 errors); focused pickaxe `Ran 1841 tests in 1.565s OK (skipped=227)`; movement with base `Ran 65 tests in 0.421s OK`; count mirror 8749 (final merged tree 8829); proof under `captures/pickaxe-feel-pass76/`; doc `docs/PICKAXE-FEEL-PASS76.md`; TEST ONLY, 0 Studio Play frames, no save, no publish.
- **Owed:** live Play look on TahaLaptop; content flags (shared CC0 tier silhouette, flat Slate contrast, thin edge) stay open. Earlier sections below stay as written.

## Update 2026-12-18 21:52 CST (Friday) (BUCK) - pickaxe feel pass 75 closed (TEST ONLY)

- **Pass 75 closed:** fix commit `39bf171a5`; head-up over the shoulder carry blended across idle, walk, run, jump, land and windup (`blendPoseState` 0.12 s, head perturb 0.05, Y >= 0.86, head clearance x >= 1.02 / y >= 1.15, torso-space shoulder grip, 0.20 s swing blend); slash linger capped 1.10-second and cleanup covers the slowest tail; white hit bar runs its own full fade. Pass 73/74 values kept.
- **Checks:** 15 new tests OK (`Ran 15 tests in 0.019s OK`, failed first 10 failures); focused pickaxe `Ran 1821 tests in 1.937s OK (skipped=227)`; movement with base `Ran 65 tests in 0.264s OK`; count mirror 8729; proof under `captures/pickaxe-feel-pass75/`; doc `docs/PICKAXE-FEEL-PASS75.md`; TEST ONLY, 0 Studio Play frames, no save, no publish.
- **Owed:** live Play look on TahaLaptop; content flags (shared CC0 tier silhouette, flat Slate contrast, thin edge) stay open. Earlier sections below stay as written.

# CURRENT STATE - 2026-12-17 02:13 UTC

This page is the quick current-state check. If an older page disagrees with this one, this one is newer.

## Update 2026-12-18 22:50 CST (Friday) (BUCK) - map audit pass 45 closed on the repo side: 20 fresh TEST ONLY non-mine walkability fixes in town and streets, 4 byte-identical pairs, focused 20 OK, 0 Play frames

**Pass 45 closed (TEST ONLY).** Pass 45 was claimed 2026-12-18 22:29 CST on fetched main `2d9c845aa` after pass 44 was found closed and pass 45 free. Fix/tests commit `85fc1188a` adds 20 fresh TEST ONLY non-mine walkability rounds in byte-identical BETA/map copies of `GreatTreeRoute`, `RusticLook`, `Clutter` and `Claim`: climb deck rails now leave open doorways at every flight, bridge, hollow and stair connection; the first flight and first rope bridge reach their decks; a collidable backing under the rope bridge planks closes gaps and open ends; the hollow trunk back wall is split into jambs and a lintel with a 2.6 wide, 6.0 tall doorway; the street stair top meets the landing step and the landing step top is flush at 12.0; the lookout stair starts on the last bridge plank; both hidden terrace ramps follow the visible stair line from street to deck top; the climb rope coil, pulley basket, bough shrine and lookout seat sit on their decks; and the claim and collect pads are flush 0.4 tall pads. All four pairs are byte-identical with `cmp`.

**Checks:** failing first `Ran 20 tests in 0.005s FAILED (failures=20)`; focused pass 45 `Ran 20 tests in 0.003s OK`; own-lane pins `test_map_pass41*` to `test_map_pass45*` -> `Ran 100 tests in 0.010s OK`; stale pins refreshed in `test_light_pass3`, `test_map_pass2_round10`, `test_map_pass43_round10` and `test_map_pass43_round20`; map suite `Ran 1641 tests in 0.820s FAILED (failures=65, errors=1, skipped=825)`, all failures and the error pre-existing outside-lane and no pass 45 or edited-module failure; count mirror 8989 after the final origin merge `4c69f9b73` (pickaxe feel passes 78-79, NPC audit pass 46, card audit pass 46 kept) in `b3b7f1d7e` (8909 after `7724a3efa`, 8889 before merge); map suite after final merge Ran 1641 tests FAILED (failures=66, errors=1, skipped=825) all pre-existing outside-lane; `proof_ledger.py --check` clean; `queue_check.py` `QUEUE OK`. TEST ONLY, 0 Studio Play frames, no Studio writes, no save, no publish; `SAVE-LOCK.md`, Boofy's 13 read-only files, protected `Pickaxe.luau`, `Tools.luau`, HUD/lighting, movement, mine/mouth/seams/colours/payout and other lanes' files untouched.

**Artifacts:** `docs/MAP-AUDIT-PASS45.md`; `captures/map-audit-pass45/round-01..20/` with `report.md`, `evidence.json`, `checks.log`, plus README, failing-first, focused, own-pin, stale-pin, map-suite, maintain and count logs; 20 `map pass 45` TEST ONLY ledger rows; Central-time `FROM: BUCK` claim and close headings; handoff, where-we-are, current-state and queue updated. **Owed:** one real Studio Play proof on TahaLaptop from `docs/MAP-AUDIT-PASS45.md` items 1-5 (0 Play frames here); map pass 46 next free if briefed.

## Update 2026-12-18 22:26 CST (Friday) (BUCK) - map audit pass 44 closed on the repo side: 20 fresh TEST ONLY non-mine map fixes at pass 43 joints and street props, 3 byte-identical pairs, focused 20 OK, 0 Play frames

**Pass 44 closed (TEST ONLY).** Pass 44 was claimed 2026-12-18 22:17 CST on fetched main `b63bb8c74` after pass 43 was found closed and pass 44 free. Fix/tests commit `7f5b6634b` adds 20 fresh TEST ONLY non-mine map rounds in byte-identical BETA/map copies of `Claim`, `RusticLook` and `Clutter`: hoist rope now reaches the arm underside and hook; windlass drum fits between its posts, rope spans bucket to drum, and crank moves outside the right post; regular cart wheels touch the sides and broken wheels stay sunk but above ground; street stair first step is grounded and top step meets the deck, the landing stair reverses to rise from the street, the rope bridge deck and slats meet the terrace top, and lantern string posts stand on the street ground; Clutter crate overlap and stack gaps are fixed, crate bands share the crate yaw, leaning boards and the board stack sit on the ground, rope-hook coils reach the hook, the pulley wheel stands upright with the rope spanning wheel to basket, the shrine candle stands upright, the carved sign mark sits flush on its board, and the town shrine cloth meets the shrine back. All three pairs are byte-identical with `cmp`.

**Checks:** failing first `Ran 20 tests in 0.005s FAILED (failures=20)`; focused pass 44 `Ran 20 tests in 0.003s OK`; own-lane pins `test_map_pass41*`, `test_map_pass42*`, `test_map_pass43*`, `test_map_pass44*` -> `Ran 80 tests in 0.011s OK`; stale pins refreshed in passes 41-43; map suite `Ran 1621 tests in 0.812s FAILED (failures=65, errors=1, skipped=825)`, all failures and the error pre-existing outside-lane and no pass 44 or edited-module failure; count mirror 8949 after final origin merge `39931382c` (8789 before merge; card audit pass 45 kept); `proof_ledger.py --check` clean; `queue_check.py` `QUEUE OK`. TEST ONLY, 0 Studio Play frames, no Studio writes, no save, no publish; `SAVE-LOCK.md`, Boofy's 13 read-only files, protected `Pickaxe.luau`, `Tools.luau`, HUD/lighting, movement, mine/mouth/seams/colours/payout and other lanes' files untouched.

**Artifacts:** `docs/MAP-AUDIT-PASS44.md`; `captures/map-audit-pass44/round-01..20/` with `report.md`, `evidence.json`, `checks.log`, plus README, failing-first, focused, own-pin, map-suite, maintain and count logs; 20 `map pass 44` TEST ONLY ledger rows; Central-time `FROM: BUCK` claim and close headings; handoff, where-we-are, current-state and queue updated. **Owed:** one real Studio Play proof on TahaLaptop from `docs/MAP-AUDIT-PASS44.md` items 1-5 (0 Play frames here); map pass 45 next free if briefed.

## Update 2026-12-18 22:07 CST Central (Friday) (BUCK) - card audit pass 44 closed on the repo side (TEST ONLY)

Card audit pass 44 closed on main `08ead204c` with fix/tests `2e629addb` and 20 fresh TEST ONLY guard rounds in `docs/CARD-AUDIT-PASS44.md`: face finite rows/names/split/slack, detail finite viewport and resize reflow, 700/1280 card slot transitions, B/overlay same-frame guards, collection scroll reset and detail reflow, server broken-save/party/reveal guards. Failing first 20 tests; focused 20 OK; card suite 1018 OK (skipped=34); count mirror 8789; proof `captures/card-audit-pass44/`; 20 TEST ONLY ledger rows. 0 Studio Play frames, no save, no publish.
## Update 2026-12-18 22:02 CST (Friday) (BUCK) - map audit pass 43 closed on the repo side: 20 fresh TEST ONLY non-mine map fixes, 8 byte-identical pairs, focused 20 OK, 0 Play frames

**Pass 43 closed (TEST ONLY).** Pass 43 was claimed 2026-12-18 21:45 CST on fetched main `71de6f4ff` after pass 42 was found closed and pass 43 free. Fix/tests commit `fb1469564` adds 20 fresh TEST ONLY non-mine map rounds in byte-identical BETA/map copies of `GreatTreeRoute`, `TreeRoute`, `RusticFinish`, `RusticForms`, `RusticShapes`, `Claim`, `CuttingHouse` and `RusticLook`: lookout lantern post and forward-facing climb mark ring; dora trunk hollow stop moved onto the hollow floor; deck roof posts stop under the roof sheets and finial caps touch their posts; Z-long fence braces run along their panels and root flares slope down into the ground; crown stack lowered to meet the trunk tip; hoist rope under the arm tip and hook; claim and collect pads no longer overlap; shelf sockets at x -1.5 resting on the shelf; cutting board beam meets the chains and bench legs stop under the bench top; windlass drum horizontal on its X axle and bucket grounded; scaffold rungs span the ladder rails; regular and broken cart wheels upright on their tread; hidden up ramp rises to the terrace deck. All eight pairs are byte-identical with `cmp`.

**Checks:** failing first `Ran 20 tests in 0.006s FAILED (failures=20)`; focused pass 43 `Ran 20 tests in 0.003s OK`; own-lane pins `test_map_pass41*`, `test_map_pass42*`, `test_map_pass43*` -> `Ran 60 tests in 0.012s OK`; stale pin `test_map_pass41_round12` updated for the corrected root flare tilt `-24`; map suite `Ran 1601 tests in 1.232s FAILED (failures=65, errors=1, skipped=825)`, all failures and the error pre-existing outside-lane and no pass 43 or edited-module failure; full suite `Ran 8734 tests in 171.072s FAILED (failures=89, errors=2, skipped=1592)`, no pass 43, own-pin or edited-module failure; count mirror 8769 after final origin merge `08ead204c`; `proof_ledger.py --check` clean; `queue_check.py` `QUEUE OK`. TEST ONLY, 0 Studio Play frames, no Studio writes, no save, no publish; `SAVE-LOCK.md`, Boofy's 13 read-only files, protected `Pickaxe.luau`, `Tools.luau`, HUD/lighting, movement, mine/mouth/seams/colours/payout and other lanes' files untouched.

**Artifacts:** `docs/MAP-AUDIT-PASS43.md`; `captures/map-audit-pass43/round-01..20/` with `report.md`, `evidence.json`, `checks.log`, plus README, failing-first, focused, own-pin, map-suite, maintain and count logs; 20 `map pass 43` TEST ONLY ledger rows; Central-time `FROM: BUCK` claim and close headings; origin/main `08ead204c` merged keeping both sides; handoff, where-we-are, current-state and queue updated. **Owed:** one real Studio Play proof on TahaLaptop from `docs/MAP-AUDIT-PASS43.md` items 1-5 (0 Play frames here); map pass 44 next free if briefed.
## Update 2026-12-18 22:03 CST (Friday) (BUCK) - NPC audit pass 45 closed (TEST ONLY)

- **Newest NPC pass:** pass 45 closed on the repo side (`docs/NPC-AUDIT-PASS45.md`, fix/tests commit `cd40963a5`, merge `ed5033627` with origin map pass 43 and card pass 44 kept): 20 fresh play-facing TEST ONLY rounds in TalkBox, NpcTalk, People, TownFolk and DeepWell; BETA/map byte-identical; focused 20 OK; all NPC 912 OK (skipped=172); final count mirror 8809; 0 Studio Play frames, no save, no publish; pass 44 and pass 27-43 guards kept; outfits untouched. TahaLaptop Studio Play check owed; no NPC pass 46 started.


## Update 2026-12-18 21:52 CST Central (Friday) (BUCK) - card audit pass 43 closed on the repo side (TEST ONLY)

Card audit pass 43 closed on current main `71de6f4ff` with fix/tests `1d886f0e1` and 20 fresh TEST ONLY guard rounds in `docs/CARD-AUDIT-PASS43.md`: face fit rows and split, detail layout/scroll at 320 and 1920, narrow viewport card limit and placement, B and overlay hide guards, collection scroll reset/clamp and toggle reflow, server pcall/table guards. Failing first 20 tests (18 failures, 2 errors); focused 20 OK; card suite 998 OK (skipped=34); final merged count mirror 8749 (final merged tree 8829); proof `captures/card-audit-pass43/`; 20 TEST ONLY ledger rows. 0 Studio Play frames, no Studio writes, no save, no publish; SAVE-LOCK, Boofy read-only files, protected Pickaxe.luau and movement/mine untouched.

## Update 2026-12-17 15:38 Central (Thursday) (BUCK) - state snapshot for pBuf and the owner (docs only)

State snapshot only: no game source, no test edit, no `SAVE-LOCK.md` edit, no save, no publish. All sections below stay as written.

- **Newest main:** `eff75601` at 2026-12-17 15:36:45 Central (21:36:45 UTC).
- **Newest completed pass per lane (all TEST ONLY, 0 Studio Play frames):**
  - Movement: pass 23 `33ce7e7f`. BETA v794 movement is the locked baseline `6b0df42f` and supersedes movement files in passes 17-23.
  - Pickaxe: pass 18 close-out `44083749`.
  - Pickaxe feel: pass 7 closed `f29845eb` (round 20 `c706f22d`).
  - Map: pass 20 close-out `a2079150`. Passes 18, 19 and 20 are all on main; the brief said up to 18.
  - World: pass 5 closed `a37aaecf` (20 of 20 rounds fixed).
  - Card: pass 8 closed `e4544128`; pass 9 rounds 01-12 are on main (round 12 `f451db60`) and pass 9 is not closed yet.
  - NPC: pass 4 closed `8724fbfe`; pass 5 rounds 01-20 are on main (round 20 `c987b71a`) and pass 5 has no close-out yet.
  - LSP: Batch 9 final cleanup `609d5a81`; 5 findings stay open on purpose.
- **Versions:** BETA saved **v794**; published **v681** (2026-12-15 19:01 UTC). The next publish carries v794.
- **SAVE-LOCK:** HOLDER PARTNER (Buffy), SINCE 2026-12-17 20:57 UTC, for Lost Meridian (place 86033568702773) map audit round 12 of 20: moving the 5 floating deck-height lanterns, Dais 3/4 view fix, FPS measure, Play route and prompts, core loop check. Not published.
- **Still owed:** Studio Play frames for every TEST ONLY pass (0 frames so far); R6 acceptance rows (rows 7 and 10 OPEN; rows 2 and 4 under the shipped blocky look; rows 5 and 6 gait re-measure); the third Studio Play pass is blocked (laptop needed, Studio lock held); owner calls below.
- **Done from the earlier queue:** gait R3 fix and map pass 13 completion are done.
- **Open owner calls, unchanged:** sprint lean number; backward sprint check (Shift+S+A/S+D denied by `BACKWARD_DOT -0.2` while shot 07 expects sprint); which tier gate is authoritative for the prompt; cadence noise; canonical ability names pippa/anwe/lyn/letty; 7 `notyet` girls in `Roster.all`; 320 px `WalletHud`/`GuidanceHud` overlap.

## Update 2026-12-17 00:20 Central (BUCK)

All times in this update are Central (Chicago). State, boards and replies only: no game source changed, no save, no publish, `SAVE-LOCK.md` untouched.

### Lock and versions
- `SAVE-LOCK.md`: **HOLDER PARTNER (Buffy)**, **SINCE 2026-12-16 22:02 Central** (10:02 pm Central), for BETA map audit round 14. **BETA saved v784**; **published v681** (2026-12-15 1:01 pm Central). No save or publish while the lock is held.
- BETA map audit: round 13 DONE (v784); round 14 running; rounds 14 to 20 remain. Hollow Lanterns round 6 DONE (v116), round 7 not started. Lost Meridian round 5 DONE (v103), round 6 not started.

### Closed and pushed
- Map pass 15 closed and pushed: 20 rounds, 60 tests, **0 Play frames**, all `TEST ONLY`; pass landed `9f084400`, highest commit `c41b3852`. Suite record then: **3072 tests, 21 failures + 1 error, 0 pass 15**.
- Pickaxe pass 9 closed (`52d2dc89`); pickaxe pass 10 running in the pickaxe chat (round 01 `ed09501d`; rounds 2 to 20 landed as `17001ce8`..`a4640c26` while this update was rebased). Movement audit pass 16 is running in the movement chat; rounds 19 `72f97d81` and 20 close-out `ca3e65af` also landed in that window.
- Sprint wind closed, simplified to 8 thin lines (`3383f01e`, on branch `origin/freebuff/f0481b14421a7914306d5477`; not on `main` at this write).

### Running now
- Pickaxe pass 10 (pickaxe chat); movement audit pass 16 (movement chat); gait R3 (separate chat; folds into movement when done; that chat then becomes the Boofy and handoff chat).
- TahaLaptop chat (local `mini me lcoal`): local `mini-me` folder cleanup, then Play checks, then a fresh Studio Play pass.
- Studio: BETA round 14 under lock since 10:02 pm Central; Hollow Lanterns round 7 and Lost Meridian round 6 not started (Lost Meridian round 5 DONE, saved v103).

### Queued later
- Map pass 16 as a real walk-around pass on TahaLaptop: walk the whole map in Studio Play and look (glitching floors, seams, every area), with real frames in the repo, per Master.
- Movement and pickaxe 20-round passes with real Play frames from TahaLaptop once the lock frees. Master can open more local chats for those.

### Open owner calls
- Sprint lean number; backward sprint block Shift+S+A/S+D (`BACKWARD_DOT -0.2` denies it while shot 07 expects sprint); which tier gate is authoritative for the prompt (`profile.pick` vs equipped tool tier); 320 px `WalletHud`/`GuidanceHud` overlap (Boofy); canonical ability names pippa/anwe/lyn/letty; 7 `notyet` girls in `Roster.all` (roselle, isolde, nellmoon, sakura, oren, vireo, halo); Boofy authorship; 15 old headingless commits (`docs/HEADING-TEST-NOTE.md`).

### Stale failures on the boards (rechecked on current main `a4640c26`)
- **Pickaxe pins:** 2 `test_map_pass3_round20` stale pins (needs the luau binary; skipped on this VM). The 1 `test_pickaxe_pass337` count pin was resynced by pickaxe round 02 `17001ce8` and now passes.
- **Movement pins and count mirrors:** the 6 movement pass 4 to 9 pins and `test_movement_pass14` count mirror were stale at the snapshot; `72f97d81` (movement pass 16 round 19) fixed them and 113 focused movement tests pass. **Still stale:** README and progress feed say 3079 while discovery on `a4640c26` is 3096; `test_count_mirror` has 2 failures. Pickaxe pass 10 should resync the mirror at close.
- **Map/parity:** `test_hl_lm_parity.test_only_named_map_files_differ_from_beta` (`MovePose.luau` differs BETA vs map copy).
- **Old proof hashes:** 8 old proof hash failures and 1 save gap hash failure (snapshot list; not reproduced here without luau/Pillow).
- **BOARD-BOOFY silence:** `test_standing_rules`; fresh Boofy reply heading posted at top of `BOARD-BOOFY.md` at 00:20 Central (on this UTC VM the test still reads the Central heading as old).
- **Card font:** `test_card_render` error (font/render on the full-suite box).
- **Heading rule:** `test_every_push_posts` lists headingless pushes (15 old commits are the owner call; newer pushes also need a heading).

### What still needs Play
- Map passes 7 to 15 real Play frames (0 so far; pass 15 has 0).
- Fresh Studio Play pass on current main (TahaLaptop chat after local folder cleanup); re-measure gait after `8231eeb9`; R6 rows 2 and 4 under the shipped blocky look; R6 rows 7 and 10 stay OPEN.
- Fresh gait Play re-measure for R6 rows 5 and 6; pickaxe clip 8860 contact frames and the one-hit three-swing pattern; five hand MeshParts and one real Play tier 2 buy proof; real Studio Play swing-match frames against clip 8860 and Master's MP4.
- BETA map audit rounds 14 to 20; Hollow Lanterns round 7; Lost Meridian round 6.
- BETA SAVE-ACK rows for v770 to v784 and a day-page refresh after Studio confirmation; raw roster dump file `GEMKIN-ROSTER-DUMP-2026-12-16.txt` not found on the laptop.
- Chibis, card art and the mine stay parked until the owner unparks them or sends the new card images.

### Boofy reply
- Posted at top of `BOARD-BOOFY.md` (00:20 Central): the 320 px `WalletHud`/`GuidanceHud` overlap, `FieldBag.luau:171` price row, `HudButtons.luau:694` tier count ("Pickaxe tier: %d of 6" while the ladder has 8 tiers) and `Config.picks` name mismatch are Boofy's calls and files; our lane did not edit them.

## Update 2026-12-17 04:52 UTC (BUCK)

Verified in git history at `cdf3dc51` and against `SAVE-LOCK.md`, `docs/BUCK-HANDOFF.md` and `README.md`. The sections below stay as written for 02:13 UTC; where they conflict with this update, both are kept.

### BETA (place 102583151469622)
- `SAVE-LOCK.md`: BETA saved **v784** by map audit round 13 (released 03:50 UTC; previous saved v781; Team Create may add intermediate versions). Published stays **v681** (2026-12-15 19:01 UTC); next publish carries v784; nothing published.
- Lock held by PARTNER (Buffy) since 04:02 UTC for **map audit round 14**: reload v784 in Play, test real phone taps at 401x778 and 750x381 for BAG, SHOP, Gemkin cards and card scroll, shop Buy, Deep Well pull and card; check new lights and the 2 HG_DeepTrail samples; lower the CaptainHall lantern. Rounds 14 to 20 remain.
- Round 13 saved edits include live `ServerScriptService.TravelDoors.Enabled=false`, DeepWellClient/GearPanel/GirlCompanions `findWait` polling, PhysicalMining pooled chip CastShadow=false, NpcTalk display-name prompt text, 5 shaft lanterns, 9 town interior lanterns, GuidanceHud/FieldBag narrow-landscape layout. Round 13 Play: root TravelDoors gone, 15 chips 0 CastShadow, 11 NPC prompts 0 raw names, CavernShaft 88 steps max dark 19.7, client log 89 entries 0 WaitForChild/error, phone bounds inside screen; 2 minor HG_DeepTrail dark samples remain. Round 13 DONE.
- `docs/SAVE-ACKS.md` still has newest BETA row **v757**; SAVE-ACK rows for v770 to v784 wait on Studio confirmation.
- Older section below says saved v778 and round 12 running; that was the state at 02:13 UTC.

### Hollow Lanterns (place 107283362385679) and Lost Meridian (place 86033568702773)
- `BOARD-BOOFY.md` 04:49 UTC: Hollow Lanterns saved **v113**, map audit **round 5 DONE** (round 6 not started). Round 5 fixed Level2/Level3 cave dark gaps with 16 fills on existing parts, retuned deep lights (160 deep+gate lights on), overlap at spawn prompt and spawn floor/arch view, sealed Hall east doorway; gates, walking and FallSave checked in Play. Open: Edit `game.PlaceVersion` still reads 99 after save ACK 113; spawn HUD still layers quest card, health bar and card panel; deep ramp towers have no on-foot Pathfinding link (lighting retuned not walked); Hall east wall close-up still very dark.
- `BOARD-BOOFY.md` 04:25 UTC: Lost Meridian saved **v96**, map audit **round 4 DONE** (round 5 not started). Round 4 fixed AccStep stairs (60 steps) and StairHead rail gap, turned on 109 and tuned 28 cave/deep/sign lights, fixed 7 unreadable Board signs, stopped Deep Well panel opening at spawn; walked DeepHall doorway, ramps, bridges, ore seam 34 and FallSave. Open: plain black R6 avatar look, `DeepWellRemotes` boot warning, 36 deep lights stay off, dark DeepHall middle, 55 ore glow triggers off, 4 `HG_Warp` prompts, earlier round 3 Deep Well pull/earned items.
- Older section below records HL **v99** round 3 DONE / round 4 running and LM **v85** round 2 DONE / round 3 running; both records stay.

### Repo landings on main since 02:13 UTC (verified in git)
- Gait Play proof fix `8231eeb9` (hip pin, travel-line gait, pop and sprint start; TEST ONLY).
- Pickaxe contact pose pass 337 source `c383d101`, heading record `842eb61e` (body faces aim, white hit flash bloom off, contact pose recomputed; stock R6 still cannot reach +0.64; TEST ONLY).
- Movement passes 10 `9f2e3e5a`, 11 `67eb1ef5`, 12 `f0ee5535` (yaw ease/wrap, FOV kick 0.25 s and local-only FOV reset, deferred runner yaw ease and seam-normalized facing; TEST ONLY), and pass 13 `cdf3dc51` (landed 04:47 UTC after the handoff: symmetric proof rounding on 21 numeric proof attributes, no-camera local FOV reset to base 70, dead runner.dir/blend tables removed; 20 pass 13 tests pass; TEST ONLY).
- Map audit pass 11 carry `89fee44c`, map audit pass 12 repo-side `66d4d262`; parallel map stream passes 11 and 12 landed too, including parallel pass 12 `b71eea92`; map spec drift fix `1967d5dd`; TEST ONLY, 0 Play frames.
- Pickaxe pass 336 `bef2a909` (fresh cooldown, 8 tier names, reach text 2 decimals); parallel pickaxe pass 8 stream up to `a8a2db29` (336 pickaxe tests pass, 0 Play frames); pickaxe test drift triage `c7348dc3`.
- Live mining wiring `79c5197e`: `Roster.luau` carries the 50-girl mining table (43 placed + 7 live-only `notyet`), `.mining` on every row, 100 abilities, 4 name diffs keep both names; TEST ONLY, Studio read-back and one Play run owed.
- BUCK-HANDOFF refreshed at `8045c228` (04:45 UTC).

### First real Studio Play pass (Local Part, laptop)
- Proof record `1d98f4fa`, tested `97a3d8bf`, v755, 11 shots x 5 frames, 0 console errors; proof records in `captures/movement-play-proof-r2/` (frames local per handoff).
- PASS: shot 01 camera, 02 vertical camera, 08 strafe, 10 heading lag, pickaxe HIT check (PickaxeHit accepted at 7.7 studs, one click = one hit at contact frame 7, MineStr 0->1, INTACT->CRACKED, duplicate ignored).
- FAIL: gait walk planted 0.057 vs >=0.70, separation 4.16 vs 2.04, sole 2.48 vs 1.03; sprint planted 0.196, separation 4.18 vs 2.51, sole 3.06 vs 1.167, slide 0.069 vs <=0.02, start overshoot 29; rotated camera 4.10/3.89/4.17/3.41 vs 2.04/1.53/1.938/1.632; back 4.18 vs 1.53; back diagonal 3.41 vs 1.632 and Shift+S+A/S+D did not sprint; stride pop 1.29 studs jump vs 0.255 and legs splay ~4.1; pickaxe contact pose head 3.278 vs +0.64, ahead 1.770 vs +2.87, seam 7.222 vs <5.40 (grip 1.398, head up, shoulder/elbow/wrist/twist pass; heavy white bloom hides pick head and seam). R6 rows 7 and 10 stay OPEN. Tested commit is before passes 6 to 9, so a fresh Play pass on current main is needed.

### Running now
- Laptop Studio (Local Part): second Studio Play pass on current main (sent 22:04 Chicago, 04:04 UTC; fresh lock + Studio read first; 11 shots x 5 frames; shot 11 adds aim/flash, duplicate-click, respawn/re-equip checks).
- Studio, BETA: map audit round 14 under lock since 04:02 UTC (round 13 DONE, v784); rounds 14 to 20 remain. Hollow Lanterns round 5 DONE (v113), round 6 not started; Lost Meridian round 4 DONE (v96), round 5 not started.
- Cloud: the 04:45 UTC handoff listed Map Audit Pass 13, Pickaxe Chop Audit Pass 337 and Movement Audit Pass 13 running. Movement Audit Pass 13 has since landed (`cdf3dc51`, 04:47 UTC); Map Audit Pass 13 and Pickaxe Chop Audit Pass 337 are not shown as landed after the handoff.

### Suite
- **2809 tests** on current main (`cdf3dc51` added 20 pass 13 tests to the 2789 count in the 04:45 handoff), 297 skipped; only `test_every_push_posts` and `test_standing_rules` fail (BOARD-BOOFY silence). `README.md` mirrors 2809; `python3 scripts/maintain.py --check --tests 2809` passes. `docs/PROOF-LEDGER.md` holds 0 PLAY FRAME, 4 PC ONLY, 455 TEST ONLY; map pass 12 rows are TEST ONLY.

### Open owner calls (from the 04:45 UTC handoff)
- Sprint lean number (repo 30-35, handoff 18-20, Play ~15; older page says clips 18-20 / 8-12 and rig Play 31.6/32; both kept).
- Backward sprint: `BACKWARD_DOT -0.2` denies Shift+S+A/S+D while shot 07 expects sprint.
- Which tier gate is authoritative for the prompt (`profile.pick` vs equipped tool tier).
- 320 px WalletHud/GuidanceHud overlap (Boofy).
- Canonical ability names pippa/anwe/lyn/letty; 7 `notyet` girls in `Roster.all`.
- Boofy ability authorship; 15 old headingless commits (`docs/HEADING-TEST-NOTE.md`).
- Older entries also keep live mining wiring fix go (landed TEST ONLY `79c5197e`) and the pickaxe rig vs locked pose call (stock R6 cannot reach clip 8860 row 7; Forge hit stays).

### Proof owed
- Second Studio Play pass result on current main; fresh gait Play re-measure; R6 rows 2, 4, 7 and 10 real Play frames; pickaxe clip 8860 contact frames, five hand MeshParts and one real Play tier 2 buy proof; map passes 7 to 12 Play frames (0 so far); BETA rounds 14 to 20; HL round 6 and LM round 5; SAVE-ACK rows for v770 to v784 and day-page refresh; raw roster dump file not found on laptop.
- Chibis, card art and the mine stay parked until the owner unparks them or sends the new card images.

## BETA (place 102583151469622)
- Saved version: **v778** (map audit round 11, 2026-12-17 01:39 UTC). Published stays **v681**. Not published.
- Map audit: rounds 1 to 11 DONE. **Round 12 is running now** (end-to-end gameplay pass in Play).
- Round 11 fixed: Sunlit and Waterfall dark samples now 0; FieldBag shop price row reads "250 Shards + 20 Glimmer"; Save.leave bound to Players.PlayerRemoving in live BetaServer.Save. Play: 1,009 lights (934 on), 52/52 seam prompts, no new fault found.
- SAVE-LOCK.md: check the header for the live holder.
- Rounds 13 to 20 remain.

## Hollow Lanterns (place 107283362385679)
- Saved version: **v99**. Map audit **round 3 DONE** (2026-12-17 02:13 UTC). **Round 4 is running.**
- Round 3 fixed: 4 working Deep Road gates (Level3 landing to Shaft Landing, Shaft Landing to Deep Hall) so all 3 deep areas are reachable; cave fade race fixed (ZoneLight.refresh and HG_CaveSync RemoteEvent, UndergroundLight holds cave clock during fade); 149 deep lights enabled (HG_Hollow_Deep 137/137, HG_DeepHall_C 10/10, HG_BasinCrossing 2/2, 0 dead); LightZone_DeepHall added with stone gate frames, aprons and 6 amber lanterns; FallSave deep spots added and gate travel forgets old ground. Verified in Play: all 4 gates both ways, walk from Shaft Landing to HG_BasinCrossing path, cave fade test, exit to surface light restored.
- Open: deep access is by warp gates, not one continuous walkable stair or tunnel; deep halls still dark away from lamps; 161 deep and gate lights on, performance not measured; Level3 gate sign partly crossed by hanging lantern; reload of saved v99 not checked.
- Own save key HiddenGemsHL / hl_profile_. Exclusive girls: Tam Wick, Nessa Gill, Oriel Tallow.

## Lost Meridian (place 86033568702773)
- Saved version: **v85**. Map audit **round 2 DONE** (2026-12-17 00:54 UTC). **Round 3 is running.**
- Round 2 fixed: Q_Target and Guidance now use LM coords; BuildState says the map is built; BETA boot modules skip in LM; Deep Well portal builds on the Tide Vault floor; two Vault.WallN slabs notched so the CavernA shaft is open; terrace parapets raised; Lantern_T4 moved; SpawnLocation moved to (0, 1.6, 2); terrace uses the Lost Meridian look. Walked terrace and rim, Vault to L3_S deck, terrace to Meridian Descent floor. All 11 ore seams raycast OK.
- Open: GalleryColumn at (0, -102.5, -355) on the deck centre line; Landing2 to Flight3 joint not walked; lower CavernA decks, Sunken Shrine, CavernB, CavernC and DeepHall_BelowB not walked; Deep Well UI and Guidance steps 2 to 5 not exercised; HG_Lost_Atmosphere haze 2.60 makes the terrace very pale; BetaServer.GateLinks waits forever for HG_Town_G0 in LM.
- Own save key HiddenGemsLM / lm_profile_. Exclusive girls: Astra Pell, Vesper Loam, Cygnet Rill.

## Other work
- HL and LM code parity with BETA is running file-only in a new chat.
- BUCK is a Buffy (repo-side). docs/WHERE-WE-ARE.md and docs/BUCK-HANDOFF.md were updated by BUCK on 2026-12-17.

## Outdated pages to update
- `docs/OPEN-LOOSE-ENDS.md` counts are from 2026-12-16 02:15 UTC.
- `docs/MAP-AUDIT-R6-CLOSE.md` says rounds 7 to 20 NOT STARTED; rounds 7 to 11 are now done.
