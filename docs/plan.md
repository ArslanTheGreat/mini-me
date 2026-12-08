# The plan so far

The premise: the operator supplies a rough idea and nothing else. The system does the
research, the building, the checking and the publishing, and leaves a paper trail detailed
enough to challenge every step.

## 1. Input contract

One file — `.pdf`, `.docx`, `.txt` or `.md` — of unstructured intent. `scripts/intake.py`
converts it to `initiatives/<slug>.md`: title, department, goal, constraints, unknowns, and
the original text. From that point the file is the run's source of truth, not the chat.

The hidden-gems run started as a 40-page proposal PDF and became
`initiatives/hidden-gems.md` in one command.

## 2. The pipeline

| Stage | What must be true to advance |
|---|---|
| **Intake** | An initiative file exists with a department and a goal. |
| **Research** | Every evidence row has a URL; unreachable sources are recorded as skipped. |
| **Plan** | Each task names its playbook section and a tier; routine work is never assigned to the orchestrator. |
| **Build** | `rojo build` succeeds from the materialised source, and no artefact path escapes the project. |
| **Verify** | `luau-analyze` strict, `luau` specs and `selene` are all clean, or the failure becomes a fix brief. |
| **Playtest** | A verdict of `pass` from an actual run. `needs_review` and `error` stop the run; `fail` feeds the next iteration. |
| **Publish** | Shield allows it under the policy mode, and the place file exists. |
| **Report** | A digest on disk with proven/not-proven sections, posted to the department channel. |

A failure loop is bounded by `--iterations` (default 2). Running out of iterations stops
the run with the reason recorded; it never reports a pass it did not earn.

## 3. Phases

**Phase 1 — one department, fully proven.** Roblox game studio: research → build → playtest
→ publish, weekly cadence per `playbooks/roblox.md`. This is the only department with a
complete product pipeline, because a Roblox place is something a machine can build, check
and publish without a human hand on a mouse.

Departments 2–4 use the same loop with different artefacts: AI short-form video
(voice-first, word-timestamped), clipping/repurposing, and TikTok Shop content. Their
playbooks exist and their Shield caps exist, but they are waiting for a Roblox run to pass
`Done Means` first — the sequencing in the original plan.

**Phase 2 — five queued modules.** Meta/TikTok ads agency, Amazon KDP colouring books, FBA
wholesale research, B2B lead dossiers, trading and probability lab. One module at a time,
each activated by adding a Shield department with caps. Until then the gate fails closed on
an unknown department, which is the intended behaviour for work that is not authorised yet.

## 4. Gates and what they mean

- **Shield policy mode.** `autopilot` executes gated actions after review and journals them;
  `strict` requires a single-use token. Caps, halts, prohibited actions and simulation-only
  trading are enforced in both.
- **Spend.** Each model call is priced from its route and charged to the department. The call
  that trips the cap is charged and then halts the department, so the ledger shows the
  overshoot rather than pretending it did not happen. `lead resume` reopens a halted
  department by hand.
- **Playtest.** Compilers do not prove fun. Only a recorded run with a passing verdict
  advances a build; a recording nobody reviewed stays `needs_review`.
- **Publish.** Open Cloud with `universe-places:write`. In autopilot it runs and is journaled;
  in strict it produces a digest and stops.
- **Audit.** Every event is hash-chained; UPDATE and DELETE on the events table are rejected
  by trigger. If the ledger cannot be written, the system halts instead of proceeding
  unaudited.

## 5. Milestones

| | Milestone | State |
|---|---|---|
| M0 | Foundation: journal, Shield, routing, overnight queue, intake | done, tested |
| M1 | Research: live Roblox trends, GitHub, cited briefs | done, tested live |
| M2 | Build/verify: Rojo toolchain, real `.rbxlx` from a proposal | done, tested live |
| M3 | Pipeline: one command, real artefacts, honest report | done in dry run |
| M4 | Playtest: Studio MCP backend chosen, harness fallback | written, not run against Studio |
| M5 | Publish: Open Cloud action, gated and journaled | written, not run live |
| M6 | Notifications: Discord channels per department, threads per run | written, tested offline |
| M7 | First real night: model CLIs + playtest + publish | needs the operator's machine |
| M8 | AI short-form department (YouTube Shorts research source) | done keyless: yt-dlp metadata + MIT GitHub snapshot fallback; no API key required |
| M9 | Phase-2 modules, one at a time | queued, fail-closed |

## 6. Open decisions

- **Model CLIs.** The plan names Opus-class for the orchestrator, DeepSeek Flash for free
  work and Kimi K3.1 Pro for logic work, but the commands are operator-supplied templates on
  purpose, so no provider is locked in.
- **Short-form trend research.** YouTube Shorts has an API; TikTok and Instagram do not offer
  public trend endpoints without approved research access, so those are recorded as skipped
  rather than scraped.
- **Ad spend.** Roblox ad pacing (20 credits/day, 200 per title) stays off until a logged
  operator playthrough sign-off exists.
- **Playtest on a Linux host.** Both captured paths need Windows today; a headless Roblox
  client is the obvious next build if the pipeline should run entirely on a server.
