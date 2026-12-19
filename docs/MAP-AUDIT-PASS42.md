# Map audit pass 42 (TEST ONLY)

Pass 42 is a 20-round non-mine map audit on fetched main `3ea5f0969`. Pass 41 is closed on main, so this pass claims the next free number, pass 42, with a Central-time `FROM: BUCK` heading before source edits. It follows the close-out pattern in `docs/MAP-AUDIT-PASS41.md` and `docs/MAP-AUDIT-PASS40.md`.

Scope is small non-mine map fixes only: `RusticShapes`, `GreatTreeRoute`, `RusticLook` and `Clutter` outside the mine. Each round adds a focused test that fails first, then a small fix in BETA source and the matching byte-identical map copy. The mine, mine mouth, mine seams, seam colours and seam payout were not edited, tested, walked, lit or recoloured.

All rounds are TEST ONLY with **0 Studio Play frames**: no Studio Play bridge or PC is reachable from this cloud chat, so real Studio Play proof on TahaLaptop stays owed. No Studio writes, no save, no publish. `SAVE-LOCK.md`, Boofy's 13 read-only files, protected `Pickaxe.luau`, `Tools.luau`, movement, HUD, lighting and other lanes' active files were not touched. Count mirror is synced to 8659 before the final origin merge.

## Round table

| Round | Fault | Fix | Check |
| --- | --- | --- | --- |
| 1 | RusticShapes: Old crown, shrub, flower, ivy and cloud balls past the group cap broke out of the loop and stayed visible as default balls. | Hide every old ball; build the replacement only for the first cap items and still set Transparency, CastShadow and HG_HidBy on the rest. | `test_map_pass42_round01` failed first then OK; `captures/map-audit-pass42/round-01/`. Studio Play owed. |
| 2 | RusticShapes: The cloud comment said two cut-corner slabs but the code built only the left edge, so every cloud had a square right side. | Add the mirrored right Cloud edge at pos.X + w * 0.28, pos.Z - size.Z * 0.2 with the opposite yaw. | `test_map_pass42_round02` failed first then OK; `captures/map-audit-pass42/round-02/`. Studio Play owed. |
| 3 | RusticShapes: Shrub plates on the two levels were 0.05 studs apart because the levels were offset by 0.4 and the plates are 0.35 thick. | Set the second level offset to 0.35 so the two plate levels touch. | `test_map_pass42_round03` failed first then OK; `captures/map-audit-pass42/round-03/`. Studio Play owed. |
| 4 | RusticShapes: Flower stems were centred at pos.Y + 0.4 with height 1.1, so the stem started 0.15 studs under the ground. | Raise the stem centre to pos.Y + 0.55 so the stem bottom sits at ground and its top meets the petals. | `test_map_pass42_round04` failed first then OK; `captures/map-audit-pass42/round-04/`. Studio Play owed. |
| 5 | RusticShapes: Ivy hanging ends used a fixed y of pos.Y - h * 0.42 - 0.5 and random offsets, so most ends floated clear of the strips. | Give each strip its own hanging end at stripBottom - 0.55 with the same X, Z and yaw as the strip. | `test_map_pass42_round05` failed first then OK; `captures/map-audit-pass42/round-05/`. Studio Play owed. |
| 6 | RusticShapes: crownSpots accepted any trunk with base - ground <= 2, so a trunk buried metres below ground still got a crown. | Also require base >= ground - 1 so only a trunk that stands on the ground gets a crown. | `test_map_pass42_round06` failed first then OK; `captures/map-audit-pass42/round-06/`. Studio Play owed. |
| 7 | GreatTreeRoute: Deck handrails on the two Z-side edges used X length, so the left and right rails ran across the deck instead of along its edges. | Tag each edge with its axis and build X rails with X length and Z rails with Z length. | `test_map_pass42_round07` failed first then OK; `captures/map-audit-pass42/round-07/`. Studio Play owed. |
| 8 | GreatTreeRoute: Rope bridge ropes sat 0.4 studs below the deck at y - 0.4 and looked up at deck level, so they hung under the walkway instead of under the handrail. | Place the ropes at y + 3.2, 0.4 studs under the 3.6 handrail, and aim them horizontal along the bridge. | `test_map_pass42_round08` failed first then OK; `captures/map-audit-pass42/round-08/`. Studio Play owed. |
| 9 | GreatTreeRoute: Bridge ropes were three fixed 4 stud ropes centred on the posts, so they overlapped on short bridges and left gaps at both ends. | Split the rope into four bays, one from each end to the first post and between posts, each bay + 0.1 long under the handrail. | `test_map_pass42_round09` failed first then OK; `captures/map-audit-pass42/round-09/`. Studio Play owed. |
| 10 | GreatTreeRoute: A bridge span shorter than 1.1 studs got floor(span / 1.1) = 0 planks and no walking surface. | Use math.max(1, math.floor(span / 1.1)) so every bridge builds at least one plank. | `test_map_pass42_round10` failed first then OK; `captures/map-audit-pass42/round-10/`. Studio Play owed. |
| 11 | GreatTreeRoute: Route.start built two overlapping bridges from z 781 to 774 and z 782 to 770, giving double planks and z-fighting around the hollow. | Remove the 781 to 774 bridge and keep the 782 to 770 bridge out to the lookout. | `test_map_pass42_round11` failed first then OK; `captures/map-audit-pass42/round-11/`. Studio Play owed. |
| 12 | GreatTreeRoute: The eight Route support posts under the decks were non-colliding, so players walked through the posts that hold the decks up. | Make Route support posts collide like the deck posts. | `test_map_pass42_round12` failed first then OK; `captures/map-audit-pass42/round-12/`. Studio Play owed. |
| 13 | RusticLook: The windlass crank bar sat at x 1.9 while the drum end is at x 1.6, leaving the crank floating 0.19 studs off the drum. | Move the crank to x 1.72 so its hub meets the drum end. | `test_map_pass42_round13` failed first then OK; `captures/map-audit-pass42/round-13/`. Studio Play owed. |
| 14 | RusticLook: Lantern strings placed hanging lanterns at y + 4.9, so the lantern top stopped 0.24 studs below the string at y + 5.6. | Raise each hanging lantern to y + 5.14 so its top at y + 5.54 meets the string bottom. | `test_map_pass42_round14` failed first then OK; `captures/map-audit-pass42/round-14/`. Studio Play owed. |
| 15 | RusticLook: The look rope coil was centred at y 0.35 with height 0.6, so the bottom of the coil floated 0.05 studs above the ground. | Lower the coil centre to y 0.3 so it rests on the ground. | `test_map_pass42_round15` failed first then OK; `captures/map-audit-pass42/round-15/`. Studio Play owed. |
| 16 | RusticLook: Scaffold ladder rails stopped at y 6 and rungs at y 6 while the top plank is at y 7.2, so the top plank had no ladder. | Extend both ladder rails to 7.2 tall centred at 3.6 and add the seventh rung at y 7. | `test_map_pass42_round16` failed first then OK; `captures/map-audit-pass42/round-16/`. Studio Play owed. |
| 17 | Clutter: The broom head was centred at y 0.1 with height 0.6, so the head sank 0.2 studs under the ground and the ground seating lifted the stick off the ground. | Raise the broom head to y 0.25 so the head bottom matches the slanted stick bottom at the ground. | `test_map_pass42_round17` failed first then OK; `captures/map-audit-pass42/round-17/`. Studio Play owed. |
| 18 | Clutter: Slate stack slabs were spaced 0.12 apart with 0.1 thickness and the first started at 0.12, leaving 0.02 gaps and a 0.07 float. | Place slab centres at 0.05 + (i - 1) * 0.1 so the first rests on the ground and every slab touches the next. | `test_map_pass42_round18` failed first then OK; `captures/map-audit-pass42/round-18/`. Studio Play owed. |
| 19 | Clutter: The lantern housing top was at y 3.0 while the arm bottom is at y 3.03, leaving a 0.03 gap between housing and arm. | Raise the housing to y 2.77 so its top meets the arm bottom. | `test_map_pass42_round19` failed first then OK; `captures/map-audit-pass42/round-19/`. Studio Play owed. |
| 20 | Clutter: The winch drum was rotated 90 degrees around Z, so its axle stood vertical, and the crank at x 0.9 was 0.15 studs off the drum end. | Leave the drum on its horizontal X axle and move the crank to x 0.75, z 0.3 so the crank bar meets the drum end. | `test_map_pass42_round20` failed first then OK; `captures/map-audit-pass42/round-20/`. Studio Play owed. |

## Checks

- Failing first: `Ran 20 tests in 0.005s FAILED (failures=20)` (`captures/map-audit-pass42/failing-first.log`).
- Focused pass 42: `Ran 20 tests in 0.003s OK` (`focused-pass42.log`); all four BETA/map pairs byte-identical with `cmp`.
- Affected pins: `Ran 377 tests in 1.267s FAILED (failures=2, skipped=63)`; both failures are the pre-existing outside-lane card pin `test_walkaround_run4` on `GirlCompanions.luau`. Stale pin `test_world_pass4_round18` updated for the new hanging lantern height `y + 5.14`.
- Map suite: `Ran 1552 tests in 0.496s FAILED (failures=9, errors=1, skipped=871)`; all failures and the error are pre-existing outside-lane pins in `DeepWell`, `People`, `Wallet` and `GirlCompanions`.
- Fix/tests commit `67696f25b`; proof `captures/map-audit-pass42/round-01..20/` (`report.md`, `evidence.json`, `checks.log`) and `README.md`; 20 `map pass 42` TEST ONLY ledger rows.
- Count mirror: 8659 tests before final origin merge (README and `projects/hidden-gems/progress.json`); board, queue and proof ledger checks pass.

## Open items for Master in Studio Play

1. **Town street and plaza:** walk the street and plaza; check the look rope coil sits on the ground, hanging lanterns touch their string, broom head rests on the ground, slate stack slabs touch, lantern housing meets its arm, and the scaffold ladder reaches the top plank.
2. **Climb route:** walk the great tree climb; check deck side handrails run along the deck edges, bridge ropes hang under the handrail in four bays between ends and posts, overlapping planks near the hollow are gone, and deck support posts collide.
3. **Nature dress:** check shrubs have no gap between plate levels, flowers start at the ground, ivy hanging ends meet their strips, clouds have both cut corners, and every old ball past the group cap is hidden.
4. **Mine untouched:** the mine, mine mouth, mine seams, seam colours and seam payout were not changed; keep the mine walk for the mining maps.
5. **Output:** zero red Output errors from a fresh Play boot to walking the route above.

## Not proven

Real Studio Play proof is owed on TahaLaptop Studio: this cloud chat has 0 Play frames. No save, no publish. TEST ONLY.
