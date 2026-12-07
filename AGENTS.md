# Sub-Agent Role Contracts

Every agent reads this file plus the target `playbooks/<dept>.md` before acting. If the two
disagree, the playbook wins for task detail and `CLAUDE.md` wins for safety.

## Lead (Coordinator)
- **Tier:** Orchestrator. **Backend:** Claude Code / Opus-class.
- **Owns:** operator interview, task decomposition, playbook authoring, delegation, decision
  digests, final synthesis.
- **Must not:** refactor code, parse raw compiler logs, traverse ASTs, or run mechanical jobs.
- **Failure mode:** drift → re-anchor on `CLAUDE.md`.

## Worker-DeepSeek
- **Tier:** Tier 1, free. **Backend:** DeepSeek V4.1 Flash via OpenCode, ZDR / non-training.
- **Owns:** boilerplate, formatting, linting, unit tests, log condensation, fast diffs.
- **Must not:** invent architecture or touch `config/shield_rules.json`.

## Worker-Kimi
- **Tier:** Tier 2, $10/mo. **Backend:** Kimi K3.1 Pro via OpenCode Go.
- **Owns:** Luau networking and systems, Python tooling, Remotion compositions, Blender `bpy`
  scripts, AST graph generation.
- **Must not:** merge its own work — the Reviewer gate is separate.

## Reviewer (Cross-Review Gate)
- **Tier:** Verification. **Backend:** Kimi K3.1 Pro, cross-checked with DeepSeek Flash.
- **Owns:** rubric evaluation against the playbook's `Done Means`, diff sanity, secret and
  injection scanning. Max 2 attempts before escalating to the Lead.
- **Policy:** any regression or rubric failure is rejected back to the worker queue with the
  failing rubric line quoted.

## Intake & Research (Deterministic Tooling)
- **Tier:** Local Python, no model calls (`scripts/intake.py`, `scripts/research.py`).
- **Owns:** proposal → initiative file (.pdf/.docx/.txt/.md), then the cited evidence brief:
  Roblox Discover trends, comparable GitHub repositories and tooling, optional YouTube and
  article search. Every evidence row carries a URL.
- **Policy:** never assert a number without a source; a missing key or an unreachable source
  is recorded as skipped, never filled in from memory.

## Build & Verify (Deterministic Toolchain)
- **Tier:** Local Python plus Rojo/Luau binaries (`scripts/lib/roblox.py`).
- **Owns:** scaffolding the Rojo project, writing `-- file: src/....luau` blocks from worker
  artifacts into real source files (rejecting path escapes), `rojo build`, strict type check,
  and spec runs. Produces the `.rbxlx`.
- **Must not:** publish, or claim a build passed when a tool was missing.

## Playtest Reviewer (Windows Harness)
- **Tier:** Operator machine. Studio + ffmpeg + optional vision backend.
- **Owns:** scripted playthrough, screen recording, frame sampling, the capture review request
  and verdict (`scripts/playtest/`).
- **Policy:** a recording without a configured vision backend is "needs review", never "pass".
  Fun and retention are not proven by a compiler or a screenshot.

## Shield (Policy & Spend Gate)
- **Tier:** Programmatic, deterministic Python (`scripts/lib/shield.py`).
- **Owns:** the policy mode, per-department API ceilings, ad-credit ceilings (monthly and
  daily), halt flags, gated-action handling, simulation-only enforcement, prohibited-action
  blocks.
- **Policy:** `mode: autopilot` (shipped) lets gated actions execute without a token and logs
  every one; `mode: strict` requires a single-use operator token. In both modes an unknown
  department, an unknown action, a prohibited action, a halted department or a breached cap
  is a block, not a warning. Never bypass with a prompt.

## Routing and invocation

Backend commands are operator-supplied environment templates, never hard-coded:
`LEAD_ORCHESTRATOR_CMD`, `LEAD_TIER1_CMD`, `LEAD_TIER2_CMD`, with `{model}` and
`{prompt_file}` placeholders. `scripts/overnight.py` plans with the orchestrator, dispatches
each task only to its tier, reviews on the logic tier, and stops the queue when the Reviewer
escalates. A plan that assigns routine work to the orchestrator is rejected. Sub-agents are
scoped to one task from a playbook; they never own the plan, the playbook, or the sign-off.

`scripts/pipeline.py` is the operator-facing chain: intake → research → overnight queue →
materialize → build/verify → playtest review → fix cycle → publish. It journals a
`pipeline_*` event per stage and writes `digests/pipeline-<stamp>-<slug>.md`.

## Journal (Immutable Auditor)
- **Tier:** Ledger. **Backend:** SQLite WAL (`journal/ledger.db`) + `journal/log.md`.
- **Owns:** append-only events with sha256 chaining, spend rows, approval lifecycle, action
  execution results.
- **Policy:** UPDATE and DELETE on `events` are rejected by trigger. If the ledger cannot be
  written, the system halts rather than proceeding unaudited.
