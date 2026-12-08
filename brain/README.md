# Hidden Gems Build Brain

This folder is the durable memory for the Hidden Gems build loop. It is deliberately
plain JSON plus a small stdlib script, not a hidden model and not a second content
pipeline. The goal is the one stated by the operator: a simple prompt should be able to
start from the accumulated research, choose the right next slice, and leave the evidence
behind for the next prompt.

## The loop

1. **Research differently.** New sources, not a repeat of the same GitHub list or the same
   creator docs. Record the source URL and one concrete finding.
2. **Compare facets.** Put several candidate features in `candidates.json` with impact,
   effort, risk, novelty, confidence and the evidence rows they rely on.
3. **Refine the pick.** `next` scores the proposed/testing queue; `brief` turns one line of
   intent into the ranked slice spec, including its evidence and definition of done. The score
   is an argument starter, not an oracle.
4. **Ship one coherent slice.** Code, tests, docs, progress feed and a local build.
5. **Verify and record.** Run `verify` with the real test/analysis/build result, mark the
   candidate shipped or rejected, and regenerate `STATE.md`.

## Commands

Run from the repository root:

```sh
python3 scripts/brain.py check
python3 scripts/brain.py status
python3 scripts/brain.py next --limit 3
python3 scripts/brain.py record --kind research \
  --title "A finding" --summary "What it means for this game" \
  --source https://kenney.nl/assets/ui-pack --tags bond,retention --confidence 0.8
python3 scripts/brain.py brief --idea "make the bond loop deeper" --write
python3 scripts/brain.py verify --tests 496 --selene 0 --analyze 0 --build "build/Hidden Gems v56.rbxlx"
python3 scripts/brain.py decide --id muse-duets --status testing --note "why now"
python3 scripts/brain.py report --write
```

`--brain PATH` or `$HIDDEN_GEMS_BRAIN` points at another folder; tests use a temporary
directory. `check` fails on a research row without a real URL, a placeholder or local host,
a duplicate id, an out-of-range score, or a candidate that cites evidence which does not
exist. `brief` is the simple-prompt entry point: it prefers candidates whose title, summary or
tags overlap the idea, then falls back to score, and prints a build contract with the
evidence, acceptance rules and commands. It writes `BRIEF.md` only with `--write`.

## Files

| File | Purpose |
| --- | --- |
| `ledger.json` | Research, decisions, experiments, metrics and lessons. Re-recording the same title/source revises the row instead of inflating evidence counts. |
| `candidates.json` | The experiment queue. `muse-bonds` is the shipped v56 slice; `muse-duets` is the highest-scoring next proposal. |
| `STATE.md` | Generated brief with counts, shipped decisions, latest evidence and the ranked next three. |
| `BRIEF.md` | Optional generated hand-off from `brief --write`; the current one-line idea, chosen slice, evidence and definition of done. |
| `../scripts/brain.py` | Deterministic CLI; no network, no model calls, no writes outside the brain folder. |
| `../scripts/test/test_brain.py` | Unit and CLI tests, including a check of this checked-in brain. |

## Scoring

```
0.32 * evidence_strength
+ 0.22 * novelty
+ 0.18 * impact/5
+ 0.10 * confidence
- 0.08 * effort/5
- 0.10 * risk/5
```

`evidence_strength` is `min(1, evidence_count / 3) * average_confidence`. The weights are
visible so a future agent can disagree with a recommendation and change the policy rather
than inventing a rationale. A candidate with no evidence can still be proposed, but it
sits below a grounded one unless its novelty and impact are exceptional.

## What the brain is not

- It does not publish, spend, call an API or modify the game.
- It does not claim that a source says more than its recorded summary.
- It does not treat repeated notes as independent evidence.
- It does not replace the verification gate: Selene, the Luau specs, the Python suite,
  `maintain.py --check` and a fresh Rojo build still decide whether a slice ships.

## v56 snapshot

The first full pass chose **Gem Muses** over a daily ritual, a walkable museum, trading and
a photo studio. The reasons and the rejected alternatives are rows in the two JSON files;
the generated brief is [STATE.md](STATE.md). The next recommendation is **Muse duets**:
pair-specific banter after two Muses reach rank two, which adds character voice without a
new map, a new currency or a power multiplier.
