# Department 1 — Roblox Game Studio

## Goal

Ship one tested, original Roblox game prototype per week: a 15–45 second core loop with a
progression ladder, a social loop, and a retention hook, built in strict Luau against
version-controlled Rojo-synced source. Launch and ad spend stay disabled until an operator
playthrough sign-off is logged.

## Execution Steps

1. **Research and distill.** Inspect open-source Roblox frameworks (Knit, ReplicaService,
   ProfileService) for loop, economy, and retention patterns. Record findings in
   `toolbox/roblox-game-design.md`. Never copy source, characters, or level logic.
2. **Spec first (three-view triplet).** Before any geometry or Luau, the Design-Spec agent
   produces: (a) hero shot spec — silhouette, focal point, lighting contrast; (b) exploded
   mechanical diagram — components, hierarchy, movement axes; (c) 3-plane turnaround sheet
   (front, top, side) at exact relative scale. Extract the numeric schema: stud dimensions
   (X, Y, Z), part-count ceiling, hex colours, material tags, emissive intensity, hinge and
   weld constraints.
3. **Build.** Worker-Kimi writes `--!strict` Luau, typed and component-based, reusing
   `toolbox/luau/` modules before adding new ones. Sync through Rojo under Git; the game must
   load from a clean checkout with `rojo serve`.
4. **Two-pass animation.** Pass 1: pose and timing keyframes (anticipation, contact,
   recovery, line of action). Pass 2: damping, micro-rotation, velocity-matched easing via
   TweenService or a spring module. No single-pass "looks close enough" animations.
5. **Persona QA.** Four isolated playtests: Speedrunner (collision, mantle, skips),
   Exploiter (fuzz every RemoteEvent/RemoteFunction on the test instance with malformed and
   out-of-order payloads, negative currency, spoofed inventory), Button-Mashing Kid
   (high-frequency async UI races in shops, inventory, dialog), Impatient Player (first 120
   seconds onboarding friction).
6. **Release gate.** Package the place file, write the digest (loop description, QA results,
   known defects, requested ad credits), and wait for operator sign-off. Ad pacing is
   **20 credits/day for 10 days, 200 per title**, and only after playthrough sign-off.
7. **Patch the playbook.** Every defect class found in QA becomes a line in this file.

## v53 lessons (Cinder Descent)

- **Specify the replacement contract, not just the hero shot.** The six authored sheets in
  `projects/hidden-gems/assets/specs/` carry front/side/top extents, seven landmark points,
  pivot, collision, LOD and VFX so a primitive can become a mesh without changing gameplay.
- **Keep a landmark expedition out of the collection roster.** The Cinder Descent reuses the
  twelve-gem award gate instead of inventing a thirteenth Atlas territory; old saves and the
  HUD count stay valid.
- **Treat a client card action as hostile input.** One `HiddenGemsAction` gateway validates
  card ownership, level, fusion, cost and deck size. There is no client reward write.
- **Verify constraint property names before a Studio run.** `SpringConstraint` uses
  `MinLength`/`MaxLength` with `LimitsEnabled`, not upper/lower limits; `IKControl` look weight
  should stay below 1 to avoid neck twist. These are now recorded in `docs/tooling.md`.
- **Depth is local, authority is server.** Lighting/fog and camera feel are client-local;
  lifts, heat damage, vehicle velocity and every gem payout stay server-owned. A local depth
  pass must do nothing at module load and should reuse the surface Atmosphere instead of
  stacking a second one; otherwise the quarry's DayNight owner fights it.
- **A cleared party is a save state.** Persist an explicit empty deck as empty; only a save
  that predates the deck field gets the automatic starter party. Otherwise the next load
  silently refills what the player cleared.
- **Cap tool activations on the server.** Tool.Activated is client-triggerable; flare, charge,
  scanner and grapple need per-player cooldowns (and the drill a restart gate) so a spammer
  cannot create unbounded parts or scans.
- **Physics numbers must fit the geometry.** A wheel's cylinder axle is local X, and a spring's
  rest length must equal the real chassis-to-axle gap; hard-coded 0.6/1.6 limits collapse a
  long-travel rig. Build vehicles on the apron's actual top surface.

## v54 lessons (frontier, water and air)

- **A bigger map needs a route proof, not just more parts.** The 960 × 720 frontier is
  authored as 51 trail rectangles plus 14 mesas; `WildsLayout.validate()` rejects a branch
  that does not touch the network and a mesa that cuts a corridor before the server builds.
- **Water surface is a level-design value, not decoration.** The reef water top must sit
  below the dock deck (Y 0.15 vs 0.95) and above the reef floor (Y −24). The first pass had
  water at Y 2, which submerged the boardwalk; a dimension check caught it.
- **Remote vehicle pads must clear their own geometry.** Put the sub pad past the ramp end
  and check the chassis footprint, not just the prompt position; otherwise the machine
  spawns intersecting the dock and physics pushes it through the basin.
- **Roblox model forward is local +Z, but `CFrame.LookVector` is −Z.** A creature built with
  its head on +Z must aim `CFrame.lookAt(position, position - tangent)` or it moonwalks
  around its orbit. Pin facing in the server spec, not by eye.
- **Ambience is wayfinding.** Give every outdoor region a positional, looping bed with a
  distance rolloff; a silent biome reads as unfinished even when its geometry is correct.

## Hard Rules

- Server authority is absolute: validate every remote payload server-side, including type,
  range, ownership, rate, and sequence. Client trust is a vulnerability.
- No `while true do` waits, no unthrottled `Heartbeat` handlers, no unbounded DataStore
  writes. Profile data through ProfileService patterns, never raw `DataStore:SetAsync` spam.
- No copyrighted franchises, trademark assets, or artist-specific styles. Original worlds only.
- No ad credit spend, place publication, or paid asset purchase without a Shield approval
  token and an operator playthrough sign-off in the journal.
- Per-department ceiling: $25/month API, 200 ad credits/month, 20/day (see
  `config/shield_rules.json`). Hitting it halts the department.
- Do not touch live player data. QA runs only on the local test instance.

## Toolbox Links

- `toolbox/luau/` — networked component patterns, spring/easing modules, remote validators.
- `toolbox/python/` — asset packaging, place-file and data-table converters.
- `toolbox/styles/` — UI palettes and layout presets (UI UX Pro Max library).
- `toolbox/roblox-game-design.md` — distilled loop/economy/retention findings.
- External: Rojo, Knit, ProfileService, ReplicaService (read for patterns, never vendored
  wholesale without a licence check).

## Done Means

All of the following must be true, and the Reviewer must quote each line with evidence:

- [ ] `rojo build` and `rojo serve` succeed from a clean checkout; no untracked generated files.
- [ ] `selene`/`luau-lint` clean; all modules `--!strict` with no `any` escape hatches.
- [ ] Every RemoteEvent/RemoteFunction has a server-side validator, and the Exploiter pass
      reports zero accepted malformed payloads (attach fuzz output to the digest).
- [ ] The three-view spec exists and the built model matches its declared stud dimensions and
      part-count ceiling within ±5%.
- [ ] Core loop is playable end to end in under 45 seconds, with a visible progression reward.
- [ ] Persona QA: four reports attached; no open P0/P1 (crash, data loss, duplication,
      free currency, sequence skip).
- [ ] `journal/ledger.db` contains the QA run, the release digest, and the operator sign-off.
