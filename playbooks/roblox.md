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
