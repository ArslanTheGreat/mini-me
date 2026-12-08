# Tooling review — 2026-12-08

The core stays Python 3.10+ stdlib-only: a fresh checkout needs no package install and a
missing optional tool is recorded as skipped, never treated as a pass. This page records the
GitHub tools worth adopting around that core, and the ones deliberately not adopted yet. It is
maintained as part of the change that evaluates them, not as a separate documentation chore.

## Built in now

- **`AGENTS.md` / `CLAUDE.md`** — the open `AGENTS.md` convention for repository-level agent
  instructions ([agents.md](https://agents.md/)); `CLAUDE.md` remains the root safety/spec
  anchor. The autonomy contract lives there so every future chat inherits the same default.
- **`scripts/maintain.py`** — stdlib-only upkeep: `--check` runs the suite and validates the
  progress feed, rendered report, mirrored test count, game-source/assets freshness, feature
  content digest and first-party local Markdown links; `--write` runs the suite and updates the
  count mirrors; `--ack-source` records source/content only after the feed prose changes. Add
  `--listener` to include the supervised listener heartbeat. This is what makes “keep the docs
  current” checkable.
- **GitHub Actions** — the existing `tests` workflow is the CI gate. It now also runs
  `python3 scripts/maintain.py --check`.
- **`pre-commit`** — optional local hook configuration is in `.pre-commit-config.yaml`; it runs
  the same full check. The tool itself is not installed in this workspace, so the config is
  ready for an operator who wants it, not claimed as exercised.

## Roblox API checks for the v53 pass

These were checked against the Creator Hub/reference docs before the modules were written,
because a wrong property name on a constraint fails only at runtime in Studio:

- **IKControl**: `Type`, `ChainRoot`, `EndEffector`, `Target`, `Weight`, `SmoothTime` and
  `Priority` are real; `SmoothTime` is a critically damped spring in seconds. A look target at
  weight 1 can twist the neck when it passes behind the character, so the client caps it at
  **0.98** ([IKControl reference](https://create.roblox.com/docs/reference/engine/classes/IKControl),
  [inverse kinematics guide](https://create.roblox.com/docs/animation/inverse-kinematics)).
- **SpringConstraint**: `LimitsEnabled` uses `MinLength`/`MaxLength`, not upper/lower limits;
  `Stiffness`, `Damping`, `FreeLength` and `MaxForce` are the suspension controls
  ([SpringConstraint reference](https://create.roblox.com/docs/reference/engine/classes/SpringConstraint)).
  The vehicle bay uses the correct min/max names.
- **ViewportFrame**: `CurrentCamera` is enough for the card avatar; no `WorldModel` is needed
  for a static holographic character. Lights inside a viewport are cosmetic only.
- **Highlight** on a server-owned vein is temporary and is destroyed by `Debris` after the
  scanner pulse; it is not a client reward path.

## Worth adding next (dev-only)

| Tool | GitHub | Why it fits | Current decision |
|---|---|---|---|
| `pre-commit` | [pre-commit/pre-commit](https://github.com/pre-commit/pre-commit) | One hook runner for the existing check; the check already runs the suite. | Config added; tool not installed here. |
| `ruff` | [astral-sh/ruff](https://github.com/astral-sh/ruff) | Fast lint/format for the Python scripts; catches dead imports and style drift. | Dev-only candidate; not a runtime dependency. |
| `typos` | [crate-ci/typos](https://github.com/crate-ci/typos) | Source-code spellchecker for docs and comments. Needs an allowlist for Roblox/Luau terms. | After the first-party docs settle. |
| `lychee` | [lycheeverse/lychee](https://github.com/lycheeverse/lychee) | Fast broken-link checker for external URLs. `maintain.py` already covers local links. | Add when external links need CI coverage. |
| `markdownlint-cli2` | [DavidAnson/markdownlint-cli2](https://github.com/DavidAnson/markdownlint-cli2) | Markdown structure lint (headings, fences, list indentation). | Optional; do not impose a style rewrite on evidence docs. |
| `git-cliff` | [orhun/git-cliff](https://github.com/orhun/git-cliff) | Changelog/release notes from conventional commits. Could eventually feed Discord, but the current progress feed is human-authored and more specific. | Not needed for the current feed. |
| `act` | [nektos/act](https://github.com/nektos/act) | Run GitHub Actions locally before pushing workflow edits. Requires Docker. | Useful when changing `.github/workflows/`; not installed here. |
| `pdoc` | [mitmproxy/pdoc](https://github.com/mitmproxy/pdoc) | Zero-config API reference from docstrings if the Python API becomes public. | Not needed; current docs are operator/task docs, not an API site. |
| MkDocs | [mkdocs/mkdocs](https://github.com/mkdocs/mkdocs) | Static docs site from Markdown. | Overkill for a five-page operator manual. |

## Evaluated and rejected for now

- **`readme-ai`** ([eli64s/readme-ai](https://github.com/eli64s/readme-ai)) — generates READMEs
  with a model. This repo’s value is that its claims are evidence-backed and reproducible;
  generated prose can drift from the journal and invent proof. Do not use it as the source of
  truth.
- **RepoHeart** ([OpenAgentHQ/repo-heart](https://github.com/OpenAgentHQ/repo-heart)) and
  **agent-maintainer** ([douglasmonsky/agent-maintainer](https://github.com/douglasmonsky/agent-maintainer))
  — capable autonomous-maintenance workflows, but they add an external AI/service and API
  surface. The core already has a deterministic check and an audit journal; revisit only with
  an explicit operator decision.
- **Renovate** ([renovatebot/renovate](https://github.com/renovatebot/renovate)) — excellent for
  dependency manifests, but the runtime deliberately has none. Adding it now would create
  maintenance for maintenance’s sake.
- **Sphinx / Read the Docs** — heavier publishing infrastructure than this operator manual
  needs; a Markdown file with a local-link check is enough.

## Adoption order

1. Keep `maintain.py --check` in CI and use `--write` after test-count changes.
2. Install `pre-commit` only when the operator wants commit-time enforcement; the local config
   is already there.
3. Add `ruff`, then `typos`, then `lychee` as dev-only hooks, not runtime imports.
4. Reconsider a docs site or API reference only when the docs have a reader other than the
   operator and coding agents.
