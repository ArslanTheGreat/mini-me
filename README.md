# mini-me — an autonomous venture studio

A minimal input goes in; a researched, built, playtested and published product comes out.

You hand it a one-page idea — a PDF of rough notes is enough. Overnight it extracts the
brief, collects cited market evidence, writes a build plan, builds the thing, runs it,
judges the result, fixes what failed, and publishes. It reports into Discord as it goes, and
every decision, spend entry and action lands in an append-only audit log.

This repository is the operating system that does it: the actual pipeline, not a demo. The
build is deterministic, the spend cap is enforced in code rather than by prompt, and the
operator panel runs on localhost.

```
document ─► initiative ─► evidence brief ─► plan queue ─► build ─► verify ─► playtest
                                                              ▲                   │
                                                              └──── fix brief ◄───┘
                                                                                  │
                                                                     publish ◄────┘
```

## What it actually does

| Stage | Script | Output |
|---|---|---|
| Intake | `scripts/intake.py` | `.pdf`/`.docx`/`.txt`/`.md` → `initiatives/<slug>.md` with front matter |
| Research | `scripts/research.py` | Cited brief: trending games, comparable GitHub repos and tooling, optional YouTube Shorts |
| Plan | `scripts/overnight.py` | Task queue per model tier, each task scoped to one playbook section |
| Build | `scripts/roblox_build.py` | Rojo project materialised from `-- file: src/....luau` blocks, `rojo build` → `.rbxlx` |
| Verify | `scripts/lib/roblox.py` | `luau-analyze --!strict`, `luau` specs, `selene` lint |
| Playtest | `scripts/playtest/` | Studio MCP client (or Windows capture harness) → verdict + captures + `review.json` |
| Publish | `scripts/lib/actions.py` | Roblox Open Cloud publish, gated by Shield |
| Inspect | `scripts/roblox_inspect.py` | Luau Execution task inside the published place: static world, boot error, veins and spawn (needs the Luau scopes) |
| Report | `scripts/pipeline.py` | `digests/pipeline-<stamp>-<slug>.md`, posted into the run's thread in its department channel |
| Progress | `scripts/pipeline.py` | One edited progress message per run, a build screenshot after verification, and the playtest's screenshots/clip, all in that thread |

One command chains those: `python3 scripts/pipeline.py run proposal.pdf --department roblox`.

## Worked example

`initiatives/hidden-gems.md` is generated from a real 40-page proposal (a gem-girl mining,
collection and idle-progression Roblox concept). The pipeline has taken it end to end in
dry-run mode: intake → evidence brief of 30 currently trending Roblox games with URLs →
plan queue → Rojo build producing `projects/hidden-gems/build/Hidden Gems.rbxlx` → report at
`digests/pipeline-20261207T010421Z-hidden-gems.md`. Publishing needs the operator's Open Cloud
key; playtesting and real screenshots need their Windows Studio machine.

## Departments

Each Shield department gets its own caps, playbook and Discord channel.

| Department | Playbook | Monthly API cap | Ad credits |
|---|---|---|---|
| `roblox` | Game studio | $25 | 200/mo, 20/day |
| `ai-videos` | Voice-first short-form | $20 | none |
| `clipping` | Clip editing and repurposing | $10 | none |
| `tiktok-shop` | Product content | $25 | none |
| `trading` | Paper and backtest only | $5 | none |

Phase-2 modules (ads agency, KDP colouring books, FBA research, B2B lead dossiers) are
queued in `playbooks/phase2-expansion.md` and fail closed: no Shield department exists for
them, so the gate blocks every call until an operator activates one.

## Quickstart

Requires Python 3.10+ and nothing else for the core loop; the Roblox toolchain is optional.

```bash
cp .env.example .env          # fill in only what you have; everything is optional
python3 scripts/lead.py init  # create the ledger
python3 scripts/pipeline.py run initiatives/hidden-gems.md --dry-run
python3 -m unittest discover -s scripts/test     # 234 tests, stdlib only
bash scripts/setup_tools.sh   # rojo, luau and selene into .tools/ (gitignored)
```

A live run needs one model-client command template per tier (`LEAD_ORCHESTRATOR_CMD`,
`LEAD_TIER1_CMD`, `LEAD_TIER2_CMD`). Without them the pipeline still builds, verifies and
reports — it just has no model to write or fix code.

## Safety model

- **Policy mode**, not a mood: `autopilot` (shipped) executes publish/upload/purchase after
  review and journals each one; `strict` demands a single-use operator token. Both modes
  enforce caps, halts, prohibited actions and simulation-only trading. There is no third
  behaviour.
- **Spend is priced per call** from each route's price table and booked against the
  department cap; the call that crosses the cap is booked *and* halts the department, so an
  overshoot is visible instead of hidden. The shipped rates are `0` because the planned
  tiers are flat-rate or local — set real prices for metered models.
- **No fabricated proof.** A missing tool, key or playtest backend is recorded as skipped,
  never as passed. The pipeline's report has separate "proven" and "not proven" sections.
- **Secrets stay in `.env`** (gitignored); each CLI loads it at startup without overriding
  values already exported, and they never appear in logs, errors or the journal.
- **Original work only.** No copyrighted franchises, trademark assets or artist-specific
  styles; synthetic media disclosures stay on.

## What is and is not proven

Verified by running it here: the chained journal; Shield modes, caps and halts; per-call
model pricing and the over-cap halt; the unattended queue with resume; document intake;
the live research brief; the Rojo/Luau/Selene toolchain and a real `.rbxlx`; the full
pipeline dry run; the dashboard's per-run spend view; the Discord bot against the live guild
(threads, progress edits and alerts); and a real Roblox Open Cloud publish — Hidden Gems went
live as place versions 7 and 10–12 on 2026-12-07 after a Studio save lock cleared (10–12 are the
save-safety, discovery, persistence and HUD passes). The private test place is
<https://www.roblox.com/games/10782124458>.

Not yet exercised: either playtest backend, the vision review, YouTube Shorts (needs
`YOUTUBE_API_KEY`), and any live model run. Hidden Gems is compiled, not played: no Studio,
capture or visual verdict was possible on this host.

## Where things live

- [`CLAUDE.md`](CLAUDE.md) — the root spec: roles, loop, safety rules, commands.
- [`AGENTS.md`](AGENTS.md) — sub-agent contracts and routing.
- [`playbooks/`](playbooks) — one SOP per department, with a `Done Means` rubric.
- [`docs/plan.md`](docs/plan.md) — the plan so far: phases, gates, milestones.
- [`docs/notes.md`](docs/notes.md) — operator notes: decisions, gotchas, first-night checklist.
- [`docs/roblox-setup.md`](docs/roblox-setup.md) — publishing credentials, Studio MCP playtests, toolchain.

No credentials are in this repository.
