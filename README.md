# mini-me â€” an autonomous venture studio

A minimal input goes in; a researched, built, playtested and published product comes out.

You hand it a one-page idea â€” a PDF of rough notes is enough. Overnight it extracts the
brief, collects cited market evidence, writes a build plan, builds the thing, runs it,
judges the result, fixes what failed, and publishes. It reports into Discord as it goes, and
every decision, spend entry and action lands in an append-only audit log.

This repository is the operating system that does it: the actual pipeline, not a demo. The
build is deterministic, the spend cap is enforced in code rather than by prompt, and the
operator panel runs on localhost.

## Operating contract

**Default to done.** You give the intent; the system owns routine upkeep. Tests, progress
feed/report, docs and mirrored counts, local link checks and listener health are part of the
change â€” not a separate chore you have to ask for. The system asks only for an irreversible
action, a missing credential, or a real ambiguity.

# 11443 tests, stdlib only
# 11420 tests, stdlib only
# 11400 tests, stdlib only
# 11398 tests, stdlib only
# 11378 tests, stdlib only
# 11358 tests, stdlib only
# 11338 tests, stdlib only
# 11318 tests, stdlib only
# 11278 tests, stdlib only
# 11218 tests, stdlib only
# 11258 tests, stdlib only
# 11158 tests, stdlib only
# 10918 tests, stdlib only
# 10915 tests, stdlib only
# 11198 tests, stdlib only
# 10855 tests, stdlib only
# 10795 tests, stdlib only
# 10835 tests, stdlib only
# 10775 tests, stdlib only
# 10755 tests, stdlib only
# 10575 tests, stdlib only
# 10655 tests, stdlib only
# 10735 tests, stdlib only


Check the current truth with `python3 scripts/maintain.py --check`; add `--listener` when the
supervised Discord listener should be checked too. After the test count changes, run
`python3 scripts/maintain.py --write`. After a game-source change, update the feed prose and run
`--write --ack-source` so the source/content freshness gate is acknowledged. Durable rules live
in [`AGENTS.md`](AGENTS.md) and [`CLAUDE.md`](CLAUDE.md), and the evaluated GitHub tool shortlist
is in [`docs/tooling.md`](docs/tooling.md).

```
document â”€â–º initiative â”€â–º evidence brief â”€â–º plan queue â”€â–º build â”€â–º verify â”€â–º playtest
                                                              â–²                   â”‚
                                                              â””â”€â”€â”€â”€ fix brief â—„â”€â”€â”€â”˜
                                                                                  â”‚
                                                                     publish â—„â”€â”€â”€â”€â”˜
```

## What it actually does

| Stage | Script | Output |
|---|---|---|
| Intake | `scripts/intake.py` | `.pdf`/`.docx`/`.txt`/`.md` â†’ `initiatives/<slug>.md` with front matter |
| Research | `scripts/research.py` | Cited market brief plus per-feature evidence from Roblox search, GitHub and YouTube (`features`); config lives in `research/features/` |
| Plan | `scripts/overnight.py` | Task queue per model tier, each task scoped to one playbook section |
| Build | `scripts/roblox_build.py` | Rojo project materialised from `-- file: src/....luau` blocks, `rojo build` â†’ `.rbxlx` |
| Verify | `scripts/lib/roblox.py` | `luau-analyze --!strict`, `luau` specs, `selene` lint |
| Playtest | `scripts/playtest/` | Direct Studio MCP Play-mode client â†’ PNGs + `playtest-report.json`; see [visual capture](docs/visual-capture.md) |
| Publish | `scripts/lib/actions.py` | Roblox Open Cloud publish, gated by Shield |
| Inspect | `scripts/roblox_inspect.py` | Luau Execution task inside the published place: static world, boot error, veins and spawn (needs the Luau scopes) |
| Report | `scripts/pipeline.py` | `digests/pipeline-<stamp>-<slug>.md`, posted into the run's thread in its department channel |
| Progress | `scripts/pipeline.py` | One edited progress message per run, a build screenshot after verification, and the playtest's screenshots/clip, all in that thread |

One command chains those: `python3 scripts/pipeline.py run proposal.pdf --department roblox`.

## Worked example

`initiatives/hidden-gems.md` is generated from a real 40-page proposal (a gem-girl mining,
collection and idle-progression Roblox concept). The pipeline has taken it end to end in
dry-run mode: intake â†’ evidence brief of 30 currently trending Roblox games with URLs â†’
plan queue â†’ Rojo build producing `projects/hidden-gems/build/Hidden Gems.rbxlx` â†’ report at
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
python3 scripts/maintain.py --check
python3 scripts/discord.py progress --post       # build/nature report into #roblox
python3 scripts/discord.py listen --post-changes # answer !progress and announce changes
bash scripts/setup_tools.sh   # rojo, luau, selene and yt-dlp into .tools/ (gitignored)
```

`bash scripts/setup_host.sh` installs everything git does not carry, including the extras the
core script skips: DejaVu fonts in `.tools/sysroot`, PyAV, `ffmpeg` and Blender. It is safe to
re-run; `--core`, `--no-blender` and `--no-ffmpeg` install less. The errors each missing piece
causes are listed in [the build toolchain notes](docs/roblox-setup.md#31-preview-stills-and-the-reveal-clip).

Keyless YouTube research needs the optional yt-dlp tool: `bash scripts/setup_tools.sh yt-dlp`.
Without it, only the GitHub daily trending snapshot is available, and that is a trending table,
not a query index, so arbitrary searches fail instead of inventing rows. No YouTube API key is
required. The setup script verifies yt-dlp against a pinned SHA-256 before running it.

A live run needs one model-client command template per tier (`LEAD_ORCHESTRATOR_CMD`,
`LEAD_TIER1_CMD`, `LEAD_TIER2_CMD`). Without them the pipeline still builds, verifies and
reports â€” it just has no model to write or fix code.

## Safety model

- **Policy mode**, not a mood: `autopilot` (shipped) executes publish/upload/purchase after
  review and journals each one; `strict` demands a single-use operator token. Both modes
  enforce caps, halts, prohibited actions and simulation-only trading. There is no third
  behaviour.
- **Spend is priced per call** from each route's price table and booked against the
  department cap; the call that crosses the cap is booked *and* halts the department, so an
  overshoot is visible instead of hidden. The shipped rates are `0` because the planned
  tiers are flat-rate or local â€” set real prices for metered models.
- **No fabricated proof.** A missing tool, key or playtest backend is recorded as skipped,
  never as passed. The pipeline's report has separate "proven" and "not proven" sections.
- **Secrets stay in `.env`** (gitignored); each CLI loads it at startup without overriding
  values already exported, and they never appear in logs, errors or the journal.
- **Original work only.** No copyrighted franchises, trademark assets or artist-specific
  styles; synthetic media disclosures stay on.

## What is and is not proven

Verified by running it here: the chained journal; Shield modes, caps and halts; per-call
model pricing and the over-cap halt; the unattended queue with resume; document intake;
the live research brief; the per-feature research collector; the Rojo/Luau/Selene toolchain and
a real `.rbxlx`; the full pipeline dry run; the dashboard's per-run spend view; the Discord
bot against the live guild (threads, progress edits and alerts); and real Roblox Open Cloud
publishes â€” this repo published Hidden Gems place versions 7, 10â€“34 and 36â€“38 on 2026-12-07; v56 was place version 64 (v52 was place version 63); the current published place is version 125.
Versions 10â€“12 were the save-safety, discovery, persistence and HUD passes; 13â€“34 add the safety
floor, spawn, edit-view map, explicit character auto-load, an equipped pickaxe, original vector
portrait cards and a first-discovery reveal, a walking/mining NPC (Mica), and the headless
inspector. Version 35 appeared between v34 and v36; this repo's next published pass was v36.
Version 36 was the first mesh pass; its inspector caught a `CFrame` bounds bug before a prop
appeared, and v37 fixed it; v38 adds the layout-key warning and revalidates. The private test place is
<https://www.roblox.com/games/10782124458>.

The v38 published place was booted successfully by the Open Cloud Luau inspector: the static
edit-view map, floor, spawn, six-vein world, vein, pickaxe pad, shared modules and the pickaxe
Tool factory (Handle, Head, weld and grip) all asserted `ok`; Mica exists with a Humanoid and
root and moved 2.69â€“5.08 studs across inspector runs while striking a vein. All **nine cave props**
were present as anchored, non-collidable, textured MeshParts, tagged with **all five uploaded
KayKit asset IDs**, sitting on the floor at nine distinct positions with 5.79 studs of minimum
centre clearance from the veins; 19 positional sound instances across four cue types were present on the veins and
pad with exact 6/6/6/1 counts and all 19 loaded. The separate client-local discovery cue also
loaded (20 instances and five cue types total), and there were no Luau errors. That is a
server-side boot check, not a visual playtest; it does not prove a live player character
receives or swings the Tool, that the HUD paints on a client, or how the new props are framed
in a real viewport.

Not yet exercised: the real Windows Studio MCP run (the client is unit-tested against a fake
stdio server), the vision review, and any live model
run. Hidden Gems is compiled, not visually played: no Studio, capture or visual verdict is
possible on this Linux host. The new direct client and exact PC command are in
[`docs/visual-capture.md`](docs/visual-capture.md).

## Where things live

- [`docs/visual-capture.md`](docs/visual-capture.md) â€” the two supported ways to give the agent real screenshots and clips from a Windows Studio machine.
- [`CLAUDE.md`](CLAUDE.md) â€” the root spec: roles, loop, safety rules, commands.
- [`AGENTS.md`](AGENTS.md) â€” sub-agent contracts and routing.
- [`playbooks/`](playbooks) â€” one SOP per department, with a `Done Means` rubric.
- [`docs/plan.md`](docs/plan.md) â€” the plan so far: phases, gates, milestones.
- [`docs/notes.md`](docs/notes.md) â€” operator notes: decisions, gotchas, first-night checklist.
- [`docs/roblox-setup.md`](docs/roblox-setup.md) â€” publishing credentials, Studio MCP playtests, toolchain.
- [`docs/free-assets.md`](docs/free-assets.md) â€” free-asset research, the integrated CC0 KayKit props, and the Roblox-provided sounds wired into the mining loop.
- [`docs/tooling.md`](docs/tooling.md) â€” evaluated GitHub tools, what is built in, and what is deliberately not adopted.

No credentials are in this repository.
