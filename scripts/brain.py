#!/usr/bin/env python3
"""A small, durable build brain for Hidden Gems.

The brain is deliberately not a model and not a mystery. It is a checked-in evidence
ledger plus a scored candidate queue, so a future one-line request can start from the
same decisions instead of rediscovering them. It never publishes, never calls a service
and never invents a source: every research row must carry a URL, and every candidate
points at evidence rows that exist.

Usage:
    python3 scripts/brain.py check
    python3 scripts/brain.py status
    python3 scripts/brain.py next --limit 3
    python3 scripts/brain.py record --kind research --title "..." \
        --summary "..." --source https://... --tags bond,retention --confidence 0.8
    python3 scripts/brain.py decide --id muse-duets --status testing --note "..."
    python3 scripts/brain.py brief --idea "make the bond loop deeper" --write
    python3 scripts/brain.py verify --tests 494 --selene 0 --analyze 0 --build "build/..."
    python3 scripts/brain.py report --write
"""

from __future__ import annotations

import argparse
import json
import os
import re
import sys
from datetime import date
from pathlib import Path
from typing import Any, Iterable
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parents[1]
DEFAULT_BRAIN = ROOT / "brain"
KINDS = {"research", "decision", "experiment", "metric", "lesson"}
ENTRY_STATUSES = {"active", "superseded", "retired"}
CANDIDATE_STATUSES = {"proposed", "testing", "shipped", "rejected", "parked"}
CONFIDENCE_RANGE = (0.0, 1.0)
SCORE_RANGE = (1, 5)
BLOCKED_HOSTS = {"example.com", "example.org", "example.net", "localhost", "127.0.0.1", "0.0.0.0"}
STOP_WORDS = {
    "a", "an", "and", "add", "build", "for", "from", "in", "into", "make", "of", "on",
    "or", "the", "this", "to", "with",
}


def brain_dir(value: str | None) -> Path:
    """Resolve a brain folder, allowing tests and operators to point elsewhere."""
    if value:
        path = Path(value)
        return path if path.is_absolute() else (Path.cwd() / path)
    env = os.environ.get("HIDDEN_GEMS_BRAIN")
    if env:
        return Path(env)
    return DEFAULT_BRAIN


def load_json(path: Path, default: dict[str, Any]) -> dict[str, Any]:
    if not path.exists():
        return default
    with path.open(encoding="utf-8") as handle:
        value = json.load(handle)
    if not isinstance(value, dict):
        raise ValueError(f"{path} must contain a JSON object")
    return value


def write_json(path: Path, value: dict[str, Any]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary = path.with_suffix(path.suffix + ".tmp")
    with temporary.open("w", encoding="utf-8") as handle:
        json.dump(value, handle, indent=2, ensure_ascii=False)
        handle.write("\n")
    temporary.replace(path)


def ledger_path(directory: Path) -> Path:
    return directory / "ledger.json"


def candidates_path(directory: Path) -> Path:
    return directory / "candidates.json"


def empty_ledger() -> dict[str, Any]:
    return {"schema": 1, "entries": []}


def empty_candidates() -> dict[str, Any]:
    return {"schema": 1, "candidates": []}


def slugify(text: str) -> str:
    words = re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")
    return (words[:60].strip("-") or "entry")


def parse_tags(value: str | Iterable[str] | None) -> list[str]:
    if value is None:
        return []
    if isinstance(value, str):
        values = value.split(",")
    else:
        values = value
    tags: list[str] = []
    for tag in values:
        clean = str(tag).strip().lower()
        if clean and clean not in tags:
            tags.append(clean)
    return tags


def today() -> str:
    return date.today().isoformat()


def validate_url(url: str) -> bool:
    """Reject placeholder, local and malformed sources, not just bad whitespace."""
    text = url.strip()
    if not text or re.search(r"\s", text):
        return False
    try:
        parsed = urlparse(text)
    except ValueError:
        return False
    if parsed.scheme not in ("http", "https"):
        return False
    host = (parsed.hostname or "").lower()
    if not host or host in BLOCKED_HOSTS or host.endswith(".invalid"):
        return False
    return "." in host


def entry_by_id(entries: list[dict[str, Any]], entry_id: str) -> dict[str, Any] | None:
    for entry in entries:
        if entry.get("id") == entry_id:
            return entry
    return None


def add_entry(
    directory: Path,
    *,
    kind: str,
    title: str,
    summary: str,
    source: str = "",
    tags: str | Iterable[str] | None = None,
    confidence: float = 0.7,
    status: str = "active",
    evidence: str | Iterable[str] | None = None,
) -> str:
    """Append one evidence row, or revise an existing row with the same title/source.

    Re-recording the same finding is a normal part of the loop. The row keeps its identity
    and gains a revision count instead of duplicating itself, so `next` does not mistake
    repeated notes for independent evidence.
    """
    if kind not in KINDS:
        raise ValueError(f"kind must be one of {sorted(KINDS)}")
    if status not in ENTRY_STATUSES:
        raise ValueError(f"status must be one of {sorted(ENTRY_STATUSES)}")
    if not title.strip() or not summary.strip():
        raise ValueError("title and summary are required")
    if kind == "research" and not validate_url(source):
        raise ValueError("a research row needs a real http(s) source")
    if source and not validate_url(source):
        raise ValueError("source must be an http(s) URL")
    confidence = float(confidence)
    if not CONFIDENCE_RANGE[0] <= confidence <= CONFIDENCE_RANGE[1]:
        raise ValueError("confidence must be between 0 and 1")

    directory.mkdir(parents=True, exist_ok=True)
    ledger = load_json(ledger_path(directory), empty_ledger())
    entries = ledger.setdefault("entries", [])
    if not isinstance(entries, list):
        raise ValueError("ledger entries must be a list")

    tags_list = parse_tags(tags)
    evidence_list = parse_tags(evidence)
    existing = None
    for entry in entries:
        if (
            entry.get("kind") == kind
            and entry.get("title") == title
            and entry.get("source", "") == source
        ):
            existing = entry
            break

    if existing is not None:
        history = existing.setdefault("history", [])
        if isinstance(history, list):
            history.append(
                {
                    "date": existing.get("updated", existing.get("created", "")),
                    "summary": existing.get("summary", ""),
                    "confidence": existing.get("confidence", 0.0),
                }
            )
        existing["summary"] = summary
        existing["tags"] = tags_list
        existing["confidence"] = confidence
        existing["status"] = status
        existing["evidence"] = evidence_list
        existing["updated"] = today()
        existing["revision"] = int(existing.get("revision", 1)) + 1
        write_json(ledger_path(directory), ledger)
        return str(existing["id"])

    base = f"{kind}-{today()}-{slugify(title)}"
    entry_id = base
    suffix = 2
    while entry_by_id(entries, entry_id) is not None:
        entry_id = f"{base}-{suffix}"
        suffix += 1
    entry = {
        "id": entry_id,
        "kind": kind,
        "title": title.strip(),
        "summary": summary.strip(),
        "source": source.strip(),
        "tags": tags_list,
        "confidence": confidence,
        "status": status,
        "evidence": evidence_list,
        "created": today(),
        "updated": today(),
        "revision": 1,
    }
    entries.append(entry)
    write_json(ledger_path(directory), ledger)
    return entry_id


def score_candidate(candidate: dict[str, Any], entries: list[dict[str, Any]]) -> float:
    """Score an experiment from explicit, inspectable signals only."""
    evidence_ids = candidate.get("evidence", [])
    if not isinstance(evidence_ids, list):
        evidence_ids = []
    found = [entry_by_id(entries, str(item)) for item in evidence_ids]
    found_entries = [item for item in found if item is not None]
    evidence_strength = min(1.0, len(found_entries) / 3.0)
    if found_entries:
        average_confidence = sum(float(item.get("confidence", 0.0)) for item in found_entries) / len(found_entries)
        evidence_strength *= average_confidence
    novelty = max(0.0, min(1.0, float(candidate.get("novelty", 0.0))))
    impact = max(SCORE_RANGE[0], min(SCORE_RANGE[1], float(candidate.get("impact", 3))))
    effort = max(SCORE_RANGE[0], min(SCORE_RANGE[1], float(candidate.get("effort", 3))))
    risk = max(SCORE_RANGE[0], min(SCORE_RANGE[1], float(candidate.get("risk", 3))))
    confidence = max(0.0, min(1.0, float(candidate.get("confidence", 0.5))))
    score = (
        0.32 * evidence_strength
        + 0.22 * novelty
        + 0.18 * (impact / 5.0)
        + 0.10 * confidence
        - 0.08 * (effort / 5.0)
        - 0.10 * (risk / 5.0)
    )
    return round(score, 4)


def rank_candidates(
    candidates: list[dict[str, Any]],
    entries: list[dict[str, Any]],
    *,
    include: set[str] | None = None,
) -> list[tuple[float, dict[str, Any]]]:
    wanted = include or {"proposed", "testing"}
    rows = []
    for candidate in candidates:
        if candidate.get("status") not in wanted:
            continue
        rows.append((score_candidate(candidate, entries), candidate))
    rows.sort(key=lambda item: (-item[0], str(item[1].get("id", ""))))
    return rows


def check(directory: Path) -> list[str]:
    """Return every contract violation. An empty list means the brain is coherent."""
    errors: list[str] = []
    ledger = load_json(ledger_path(directory), empty_ledger())
    candidates = load_json(candidates_path(directory), empty_candidates())
    for name, value in (("ledger", ledger), ("candidates", candidates)):
        if value.get("schema") != 1:
            errors.append(f"{name}: schema must be 1")
    entries = ledger.get("entries", [])
    if not isinstance(entries, list):
        errors.append("ledger: entries must be a list")
        entries = []
    ids: set[str] = set()
    for index, entry in enumerate(entries):
        label = f"ledger[{index}]"
        if not isinstance(entry, dict):
            errors.append(f"{label}: must be an object")
            continue
        entry_id = str(entry.get("id", ""))
        if not entry_id:
            errors.append(f"{label}: missing id")
        elif entry_id in ids:
            errors.append(f"{label}: duplicate id {entry_id}")
        ids.add(entry_id)
        if entry.get("kind") not in KINDS:
            errors.append(f"{label}: invalid kind")
        if not str(entry.get("title", "")).strip():
            errors.append(f"{label}: missing title")
        if not str(entry.get("summary", "")).strip():
            errors.append(f"{label}: missing summary")
        confidence = entry.get("confidence")
        if not isinstance(confidence, (int, float)) or not 0 <= float(confidence) <= 1:
            errors.append(f"{label}: confidence must be 0..1")
        if entry.get("status") not in ENTRY_STATUSES:
            errors.append(f"{label}: invalid status")
        if not isinstance(entry.get("tags"), list):
            errors.append(f"{label}: tags must be a list")
        source = str(entry.get("source", ""))
        if entry.get("kind") == "research" and not validate_url(source):
            errors.append(f"{label}: research needs a valid source URL")
        elif source and not validate_url(source):
            errors.append(f"{label}: source is not a URL")

    candidate_rows = candidates.get("candidates", [])
    if not isinstance(candidate_rows, list):
        errors.append("candidates: candidates must be a list")
        candidate_rows = []
    candidate_ids: set[str] = set()
    for index, candidate in enumerate(candidate_rows):
        label = f"candidate[{index}]"
        if not isinstance(candidate, dict):
            errors.append(f"{label}: must be an object")
            continue
        candidate_id = str(candidate.get("id", ""))
        if not candidate_id:
            errors.append(f"{label}: missing id")
        elif candidate_id in candidate_ids:
            errors.append(f"{label}: duplicate id {candidate_id}")
        candidate_ids.add(candidate_id)
        if candidate.get("status") not in CANDIDATE_STATUSES:
            errors.append(f"{label}: invalid status")
        if not str(candidate.get("title", "")).strip():
            errors.append(f"{label}: missing title")
        for field in ("impact", "effort", "risk"):
            value = candidate.get(field)
            if not isinstance(value, (int, float)) or not SCORE_RANGE[0] <= float(value) <= SCORE_RANGE[1]:
                errors.append(f"{label}: {field} must be 1..5")
        novelty = candidate.get("novelty")
        if not isinstance(novelty, (int, float)) or not 0 <= float(novelty) <= 1:
            errors.append(f"{label}: novelty must be 0..1")
        confidence = candidate.get("confidence")
        if not isinstance(confidence, (int, float)) or not 0 <= float(confidence) <= 1:
            errors.append(f"{label}: confidence must be 0..1")
        evidence = candidate.get("evidence", [])
        if not isinstance(evidence, list):
            errors.append(f"{label}: evidence must be a list")
            continue
        for evidence_id in evidence:
            if str(evidence_id) not in ids:
                errors.append(f"{label}: dangling evidence {evidence_id}")
    return errors


def status(directory: Path) -> str:
    ledger = load_json(ledger_path(directory), empty_ledger())
    candidates = load_json(candidates_path(directory), empty_candidates())
    entries = [item for item in ledger.get("entries", []) if isinstance(item, dict)]
    rows = [item for item in candidates.get("candidates", []) if isinstance(item, dict)]
    kind_counts: dict[str, int] = {}
    for entry in entries:
        kind = str(entry.get("kind"))
        kind_counts[kind] = kind_counts.get(kind, 0) + 1
    status_counts: dict[str, int] = {}
    for candidate in rows:
        state = str(candidate.get("status"))
        status_counts[state] = status_counts.get(state, 0) + 1
    ranked = rank_candidates(rows, entries)
    lines = [
        f"Brain: {directory}",
        f"Evidence: {len(entries)} rows ({', '.join(f'{k}={v}' for k, v in sorted(kind_counts.items())) or 'empty'})",
        f"Candidates: {len(rows)} ({', '.join(f'{k}={v}' for k, v in sorted(status_counts.items())) or 'empty'})",
    ]
    if ranked:
        score, top = ranked[0]
        lines.append(f"Next: {top.get('title')} [{top.get('id')}] score={score}")
    else:
        lines.append("Next: no proposed candidate — add evidence and a candidate")
    if not ledger_path(directory).exists() or not candidates_path(directory).exists():
        lines.append("Warning: one or both brain files are missing; run check after seeding")
    return "\n".join(lines)


def next_markdown(directory: Path, limit: int = 3) -> str:
    ledger = load_json(ledger_path(directory), empty_ledger())
    candidates = load_json(candidates_path(directory), empty_candidates())
    entries = [item for item in ledger.get("entries", []) if isinstance(item, dict)]
    rows = [item for item in candidates.get("candidates", []) if isinstance(item, dict)]
    ranked = rank_candidates(rows, entries)[: max(1, limit)]
    if not ranked:
        return "_No proposed experiments. Add one to `brain/candidates.json`._"
    lines = ["| Score | Candidate | Status | Evidence | Why |", "| --- | --- | --- | --- | --- |"]
    for score, candidate in ranked:
        candidate_tags = candidate.get("tags", [])
        if not candidate_tags:
            candidate_tags = []
            for evidence_id in candidate.get("evidence", []):
                entry = entry_by_id(entries, str(evidence_id))
                if entry:
                    for tag in entry.get("tags", []):
                        if tag not in candidate_tags:
                            candidate_tags.append(tag)
        why = ", ".join(str(tag) for tag in candidate_tags[:4]) or "—"
        lines.append(
            f"| {score:.4f} | {candidate.get('title')} (`{candidate.get('id')}`) | "
            f"{candidate.get('status')} | {len(candidate.get('evidence', []))} rows | {why} |"
        )
    return "\n".join(lines)


def brief(directory: Path, idea: str, limit: int = 3, force: bool = False) -> str:
    """Turn one line of intent into the next inspectable slice spec.

    The brief is deterministic: it prefers candidates whose title, summary or tags overlap
    the idea, then falls back to the brain's scored order. It never invents evidence and it
    never publishes anything.
    """
    idea = idea.strip()
    if not idea:
        raise ValueError("an idea is required")
    ledger = load_json(ledger_path(directory), empty_ledger())
    candidates = load_json(candidates_path(directory), empty_candidates())
    entries = [item for item in ledger.get("entries", []) if isinstance(item, dict)]
    rows = [item for item in candidates.get("candidates", []) if isinstance(item, dict)]
    ranked = rank_candidates(rows, entries)
    if not ranked:
        return f"# Build brief — {idea}\n\n_No proposed candidate in the brain yet._"

    words = {
        word for word in re.findall(r"[a-z0-9]+", idea.lower())
        if len(word) > 2 and word not in STOP_WORDS
    }

    def relevance(candidate: dict[str, Any]) -> int:
        evidence_text = " ".join(
            str(entry.get("tags", []))
            for evidence_id in candidate.get("evidence", [])
            for entry in [entry_by_id(entries, str(evidence_id))]
            if entry is not None
        )
        haystack = " ".join(
            [
                str(candidate.get("title", "")),
                str(candidate.get("summary", "")),
                " ".join(str(tag) for tag in candidate.get("tags", [])),
                evidence_text,
            ]
        ).lower()
        return sum(1 for word in words if word in haystack)

    ranked.sort(key=lambda item: (-relevance(item[1]), -item[0], str(item[1].get("id", ""))))
    if relevance(ranked[0][1]) == 0 and not force:
        return "\n".join(
            [
                f"# Build brief — {idea}",
                "",
                "_No candidate in the brain matches this idea yet._",
                "",
                "The score-ranked fallback is deliberately **not** used, because handing back an",
                "unrelated slice is worse than asking for one more candidate. Add the idea to",
                "`brain/candidates.json` with its evidence, or re-run with `--force` to use the",
                "existing queue as a starting point.",
                "",
                "```json",
                "{",
                '  "id": "short-kebab-id",',
                f'  "title": "{idea[:60]}",',
                '  "summary": "One player-facing sentence.",',
                '  "status": "proposed",',
                '  "impact": 3, "effort": 3, "risk": 2,',
                '  "novelty": 0.5, "confidence": 0.5,',
                '  "evidence": []',
                "}",
                "```",
                "",
            ]
        )
    score, top = ranked[0]
    chosen = top.get("title", "Untitled candidate")
    chosen_id = top.get("id", "unknown")
    lines = [
        f"# Build brief — {idea}",
        "",
        f"**Chosen slice:** {chosen} (`{chosen_id}`) · score `{score:.4f}` · status "
        f"`{top.get('status', 'proposed')}`.",
        "",
        "## Intent",
        "",
        idea,
        "",
        "## Why this slice",
        "",
        str(top.get("summary", "No summary.")),
        "",
        "The score rewards evidence strength and novelty, and penalises effort and risk. It is an",
        "ordering policy, not a promise that the slice will be fun.",
        "",
        "## Evidence to preserve",
        "",
    ]
    evidence_ids = top.get("evidence", [])
    if evidence_ids:
        for evidence_id in evidence_ids:
            entry = entry_by_id(entries, str(evidence_id))
            if entry is None:
                continue
            source = f" — <{entry.get('source')}>" if entry.get("source") else ""
            lines.append(
                f"- **{entry.get('title')}** ({entry.get('kind')}, "
                f"confidence {entry.get('confidence')}){source}"
            )
    else:
        lines.append("_No linked evidence. Record at least three rows before building._")
    lines += [
        "",
        "## Slice contract",
        "",
        "- [ ] One coherent player-facing change; preserve every existing system.",
        "- [ ] Server owns rewards, selection and persistence; the client only presents.",
        "- [ ] Schema migration is backward-compatible and tamper-clamped.",
        "- [ ] No sexualized character, no purchasable affection, no pay-to-win stat.",
        "- [ ] Touch targets are at least 44 px and the compact layout is specified.",
        "- [ ] Selene, strict analysis, every Luau spec, the Python suite and `maintain.py --check` pass.",
        "- [ ] Update `progress.json`, the README, the authored spec and this brain; record the verification metric.",
        "- [ ] No publish or deploy without explicit operator approval.",
        "",
        "## Compare, then decide",
        "",
        next_markdown(directory, limit),
        "",
        "## Commands",
        "",
        "```sh",
        "python3 scripts/brain.py check",
        "python3 scripts/brain.py brief --idea \"…\" --write",
        "python3 scripts/brain.py decide --id … --status testing --note 'why this is next'",
        "python3 scripts/maintain.py --check",
        "```",
        "",
        "The brain does not write code, spend or publish. This brief is the hand-off: an agent can",
        "follow it without asking the operator to restate the loop.",
        "",
    ]
    return "\n".join(lines)


def verify(
    directory: Path,
    *,
    tests: int,
    selene: int,
    analyze: int,
    build: str,
) -> str:
    """Record the actual gate result as a metric row, revising the same snapshot."""
    if tests < 0 or selene < 0 or analyze < 0:
        raise ValueError("counts cannot be negative")
    build_text = build.strip()
    if not build_text:
        raise ValueError("build artifact is required")
    build_path = Path(build_text)
    candidates = [build_path]
    if not build_path.is_absolute():
        candidates += [
            Path.cwd() / build_text,
            ROOT / build_text,
            ROOT / "projects" / "hidden-gems" / build_text,
        ]
    if not any(path.exists() for path in candidates):
        raise ValueError(f"build artifact does not exist: {build_text}")
    summary = (
        f"tests={tests}; selene_errors={selene}; analyze_errors={analyze}; "
        f"build={build_text}; recorded={today()}"
    )
    return add_entry(
        directory,
        kind="metric",
        title="Verification snapshot",
        summary=summary,
        tags="verification,gate",
        confidence=1.0,
    )


def report(directory: Path) -> str:
    ledger = load_json(ledger_path(directory), empty_ledger())
    candidates = load_json(candidates_path(directory), empty_candidates())
    entries = [item for item in ledger.get("entries", []) if isinstance(item, dict)]
    rows = [item for item in candidates.get("candidates", []) if isinstance(item, dict)]
    shipped = [item for item in rows if item.get("status") == "shipped"]
    rejected = [item for item in rows if item.get("status") == "rejected"]
    tags: dict[str, int] = {}
    for entry in entries:
        for tag in entry.get("tags", []):
            tags[str(tag)] = tags.get(str(tag), 0) + 1
    lines = [
        "# Hidden Gems Build Brain",
        "",
        f"_Generated {today()} from `brain/ledger.json` and `brain/candidates.json`._",
        "",
        "This is the durable loop: research, record the evidence, compare candidate facets,",
        "ship one coherent slice, verify it, and leave the next experiment ranked. It is a",
        "stdlib ledger, not a hidden model, and every recommendation is inspectable.",
        "",
        "## State",
        "",
        f"- Evidence rows: **{len(entries)}**",
        f"- Candidates: **{len(rows)}** ({len(shipped)} shipped, {len(rejected)} rejected)",
        f"- Tags: {', '.join(f'{tag} ({count})' for tag, count in sorted(tags.items())) or '—'}",
        "",
        "## Next experiments",
        "",
        next_markdown(directory, 3),
        "",
        "## Shipped decisions",
        "",
    ]
    if shipped:
        lines += ["| Candidate | Decision |", "| --- | --- |"]
        for candidate in shipped:
            note = str(candidate.get("decision", candidate.get("summary", ""))).replace("|", "\\|")
            lines.append(f"| {candidate.get('title')} | {note} |")
    else:
        lines.append("_Nothing shipped yet._")
    lines += ["", "## Latest evidence", ""]
    for entry in sorted(entries, key=lambda item: str(item.get("updated", "")), reverse=True)[:8]:
        source = f" — <{entry.get('source')}>" if entry.get("source") else ""
        lines.append(f"- **{entry.get('title')}** ({entry.get('kind')}, {entry.get('confidence')}){source}")
    lines += [
        "",
        "## Loop",
        "",
        "```sh",
        "python3 scripts/brain.py check",
        "python3 scripts/brain.py next --limit 3",
        "python3 scripts/brain.py record --kind research --title '…' --summary '…' --source https://…",
        "python3 scripts/brain.py brief --idea 'one line of intent' --write",
        "python3 scripts/brain.py verify --tests 496 --selene 0 --analyze 0 --build projects/hidden-gems/build/…",
        "python3 scripts/brain.py decide --id … --status testing --note 'why this is next'",
        "python3 scripts/brain.py report --write",
        "```",
        "",
        "The brain does not publish or spend. A candidate is a proposal for a human-readable",
        "slice; the actual build still has to pass Selene, the Luau specs, the Python suite",
        "and `maintain.py --check`.",
        "",
    ]
    return "\n".join(lines)


def decide(directory: Path, candidate_id: str, state: str, note: str) -> None:
    if state not in CANDIDATE_STATUSES:
        raise ValueError(f"status must be one of {sorted(CANDIDATE_STATUSES)}")
    data = load_json(candidates_path(directory), empty_candidates())
    rows = data.get("candidates", [])
    if not isinstance(rows, list):
        raise ValueError("candidate rows must be a list")
    for candidate in rows:
        if isinstance(candidate, dict) and candidate.get("id") == candidate_id:
            candidate["status"] = state
            candidate["decision"] = note.strip()
            candidate["decided"] = today()
            write_json(candidates_path(directory), data)
            return
    raise ValueError(f"unknown candidate {candidate_id}")


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--brain", help="brain folder (default: repo brain/, or $HIDDEN_GEMS_BRAIN)")
    sub = parser.add_subparsers(dest="command", required=True)

    sub.add_parser("check", help="validate both JSON files and every evidence link")
    sub.add_parser("status", help="print counts and the highest-scoring next experiment")

    next_parser = sub.add_parser("next", help="rank proposed/testing candidates")
    next_parser.add_argument("--limit", type=int, default=3)

    brief_parser = sub.add_parser("brief", help="turn a one-line idea into the next slice spec")
    brief_parser.add_argument("--idea", required=True)
    brief_parser.add_argument("--limit", type=int, default=3)
    brief_parser.add_argument("--write", action="store_true", help="write brain/BRIEF.md")
    brief_parser.add_argument("--force", action="store_true", help="use the score-ranked fallback when nothing matches")

    verify_parser = sub.add_parser("verify", help="record the actual verification gate as a metric row")
    verify_parser.add_argument("--tests", type=int, required=True)
    verify_parser.add_argument("--selene", type=int, default=0)
    verify_parser.add_argument("--analyze", type=int, default=0)
    verify_parser.add_argument("--build", required=True)

    record_parser = sub.add_parser("record", help="append or revise one evidence row")
    record_parser.add_argument("--kind", required=True, choices=sorted(KINDS))
    record_parser.add_argument("--title", required=True)
    record_parser.add_argument("--summary", required=True)
    record_parser.add_argument("--source", default="")
    record_parser.add_argument("--tags", default="")
    record_parser.add_argument("--evidence", default="")
    record_parser.add_argument("--confidence", type=float, default=0.7)
    record_parser.add_argument("--status", default="active", choices=sorted(ENTRY_STATUSES))

    decide_parser = sub.add_parser("decide", help="set a candidate status and decision note")
    decide_parser.add_argument("--id", required=True)
    decide_parser.add_argument("--status", required=True, choices=sorted(CANDIDATE_STATUSES))
    decide_parser.add_argument("--note", default="")

    report_parser = sub.add_parser("report", help="render the brain brief")
    report_parser.add_argument("--write", action="store_true", help="write brain/STATE.md")

    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    directory = brain_dir(args.brain)
    try:
        if args.command == "check":
            errors = check(directory)
            if errors:
                print("Brain check failed:")
                for error in errors:
                    print(f"  - {error}")
                return 1
            print(f"Brain check passed: {directory}")
            return 0
        if args.command == "status":
            print(status(directory))
            return 0
        if args.command == "next":
            text = next_markdown(directory, args.limit)
            print(text)
            return 0
        if args.command == "brief":
            text = brief(directory, args.idea, args.limit, args.force)
            if args.write:
                path = directory / "BRIEF.md"
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_text(text, encoding="utf-8")
                print(f"Wrote {path}")
            else:
                print(text)
            return 0
        if args.command == "record":
            entry_id = add_entry(
                directory,
                kind=args.kind,
                title=args.title,
                summary=args.summary,
                source=args.source,
                tags=args.tags,
                evidence=args.evidence,
                confidence=args.confidence,
                status=args.status,
            )
            print(f"Recorded {entry_id}")
            return 0
        if args.command == "verify":
            entry_id = verify(
                directory,
                tests=args.tests,
                selene=args.selene,
                analyze=args.analyze,
                build=args.build,
            )
            print(f"Recorded {entry_id}")
            return 0
        if args.command == "decide":
            decide(directory, args.id, args.status, args.note)
            print(f"Updated {args.id} -> {args.status}")
            return 0
        if args.command == "report":
            text = report(directory)
            if args.write:
                path = directory / "STATE.md"
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_text(text, encoding="utf-8")
                print(f"Wrote {path}")
            else:
                print(text)
            return 0
    except (ValueError, OSError, json.JSONDecodeError) as error:
        print(f"brain: {error}", file=sys.stderr)
        return 1
    return 2


if __name__ == "__main__":
    sys.exit(main())
