#!/usr/bin/env python3
"""Overnight runner: one initiative in, a reviewed task queue and morning digest out.

The plan's loop, unattended (plan §1):

    interview (initiative file) -> plan -> delegate to tier1/tier2 -> Reviewer
    -> Shield -> digest -> journal

Hard properties, enforced here rather than by prompt:

* the orchestrator plans and synthesises but never executes a task;
* gated actions (publish, spend, upload, deploy) follow the Shield policy mode: in
  `autopilot` the runner executes them through `lib/actions.py` and journals the outcome,
  in `strict` they wait for an operator approval token;
* a review that fails twice stops the queue and escalates to the operator;
* every model call is priced from the route's price table and charged to the department,
  so the Shield API cap binds on unattended runs too.

Examples
--------
    python3 scripts/overnight.py run initiatives/example-roblox.md --dry-run
    python3 scripts/overnight.py run initiatives/example-roblox.md
    python3 scripts/overnight.py resume 20261206T230000Z-example-roblox

Exit codes: 0 complete, 3 needs operator (approval or escalation), 2 configuration error.
"""

from __future__ import annotations

import argparse
import json
import os
import re
import sys
import time
import urllib.error
import urllib.request
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Any, Callable

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from lib import (  # noqa: E402
    actions,
    backends,
    discord_bot,
    env,
    journal,
    shield as shield_lib,
)

EXIT_OK = 0
EXIT_CONFIG = 2
EXIT_NEEDS_OPERATOR = 3

PLAYBOOK_DIR = ROOT / "playbooks"
STATE_DIR = ROOT / "state" / "runs"
ARTIFACT_DIR = ROOT / "state" / "artifacts"
DIGEST_DIR = ROOT / "digests"
TASK_TIERS = ("tier1", "tier2")

#: Gated actions that upload a built place, so they need the project's build output rather
#: than the Markdown artifact they came from.
PLACE_ACTIONS = ("publish", "upload")


def _usable_place(path: Path | None) -> Path | None:
    """A place file that can actually be uploaded: a real, non-empty file."""
    if path is None:
        return None
    return path if path.is_file() and path.stat().st_size > 0 else None


class PlanError(Exception):
    """The initiative or the orchestrator's plan cannot be executed."""


class SpendHalt(Exception):
    """A model call cannot be charged without breaking the department's API cap."""


@dataclass
class Initiative:
    path: str
    department: str
    brief: str
    budget_usd: float = 0.0
    ad_credits: float = 0.0


@dataclass
class Task:
    id: str
    title: str
    tier: str
    acceptance: str = ""
    gated_action: str | None = None
    status: str = "pending"  # pending | done | awaiting_approval | escalated
    attempts: int = 0
    artifact: str | None = None
    review: str = ""
    action: dict[str, Any] | None = None  # result of an executed gated action


# --------------------------------------------------------------------- initiative
def load_initiative(path: str | Path) -> Initiative:
    target = Path(path)
    try:
        text = target.read_text(encoding="utf-8")
    except FileNotFoundError as exc:
        raise PlanError(f"initiative not found: {target}") from exc
    if not text.lstrip().startswith("---"):
        raise PlanError(
            f"{target}: initiative needs front matter with at least `department: <name>`"
        )
    _, front, brief = text.split("---", 2)
    meta: dict[str, str] = {}
    for line in front.strip().splitlines():
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        key, _, value = line.partition(":")
        meta[key.strip().lower()] = value.strip()
    if not meta.get("department"):
        raise PlanError(f"{target}: front matter is missing `department:`")
    if not brief.strip():
        raise PlanError(f"{target}: initiative has no brief below the front matter")
    try:
        budget = float(meta.get("budget_usd") or 0.0)
        credits = float(meta.get("ad_credits") or 0.0)
    except ValueError as exc:
        raise PlanError(f"{target}: budget_usd and ad_credits must be numbers") from exc
    return Initiative(
        path=str(target),
        department=meta["department"],
        brief=brief.strip(),
        budget_usd=budget,
        ad_credits=credits,
    )


# ------------------------------------------------------------------------ prompts
def plan_prompt(
    initiative: Initiative, playbook: str, max_tasks: int, *, autopilot: bool = True
) -> str:
    schema = (
        '{"tasks": [{"title": "imperative task", "tier": "tier1", '
        '"acceptance": "how the Reviewer proves it", "gated_action": null}]}'
    )
    gated_rule = (
        "- A step that publishes, uploads, deploys or spends carries a gated_action and is "
        "executed automatically when the queue reaches it.\n"
        if autopilot
        else "- A step that publishes, uploads, deploys or spends carries a gated_action and is "
        "never executed overnight; it becomes a morning sign-off item.\n"
    )
    return (
        "You are the Lead Coordinator. Decompose one initiative into an ordered task queue.\n\n"
        f"Department: {initiative.department}\n"
        f"Initiative brief:\n{initiative.brief}\n\n"
        f"Department playbook:\n{playbook}\n\n"
        "Routing rules:\n"
        "- tier1 (free): drafting, formatting, linting, boilerplate, tests, log condensation.\n"
        "- tier2 (paid logic): Luau systems, Python tooling, 3D/spec work, AST work.\n"
        "- The orchestrator never executes a task; every task is tier1 or tier2.\n"
        f"- At most {max_tasks} tasks, ordered by dependency.\n"
        f"{gated_rule}\n"
        f"Return JSON only, matching: {schema}\n"
    )


def worker_prompt(initiative: Initiative, task: Task, playbook: str) -> str:
    return (
        f"You are a {task.tier} worker in the {initiative.department} department.\n"
        f"Produce the artifact for exactly this task: {task.title}\n"
        f"Acceptance criteria: {task.acceptance or 'the Done Means lines that apply'}\n\n"
        f"Initiative brief:\n{initiative.brief}\n\n"
        f"Playbook (Hard Rules are binding):\n{playbook}\n\n"
        "Return only the artifact in Markdown. Do not publish, upload, deploy, spend, or "
        "invent credentials. If the task needs a human decision, say so at the top.\n"
    )


def review_prompt(task: Task, playbook: str, artifact: str) -> str:
    schema = '{"verdict": "pass"|"fail", "failing": ["rubric line", "..."], "notes": "..."}'
    return (
        "You are the Reviewer. Judge the artifact against the playbook Done Means section.\n"
        f"Task: {task.title}\nAcceptance: {task.acceptance}\n\n"
        f"Playbook:\n{playbook}\n\n"
        f"Artifact:\n{artifact[:12000]}\n\n"
        "Reject on any unmet rubric line, leaked secret, or unapproved external action.\n"
        f"Return JSON only: {schema}\n"
    )


def _json_block(text: str) -> Any:
    body = text.strip()
    fence = re.search(r"```(?:json)?\s*(\{.*\})\s*```", body, re.S)
    if fence:
        body = fence.group(1)
    else:
        start, end = body.find("{"), body.rfind("}")
        if start >= 0 and end > start:
            body = body[start : end + 1]
    try:
        return json.loads(body)
    except json.JSONDecodeError as exc:
        raise PlanError(f"expected JSON, got: {text.strip()[:200]}") from exc


# ------------------------------------------------------------------------- runner
class Runner:
    def __init__(
        self,
        initiative: Initiative,
        *,
        dry_run: bool = False,
        max_tasks: int = 6,
        author: str = "overnight",
        notify: bool = True,
        routing: dict | None = None,
        db_path: str | Path | None = None,
        md_path: str | Path | None = None,
        halt_dir: str | Path | None = None,
        rules_path: str | Path | None = None,
        mode: str | None = None,
        action_executor: Callable[..., actions.ActionResult] | None = None,
        discord: Any | None = None,
        state_dir: str | Path | None = None,
        artifact_dir: str | Path | None = None,
        digest_dir: str | Path | None = None,
        orchestrator: backends.Backend | None = None,
        workers: dict[str, backends.Backend] | None = None,
        reviewer: backends.Backend | None = None,
        plan_only: bool = False,
        project: str | Path | None = None,
        place: str | Path | None = None,
        defer_gated: bool = False,
        prior: dict | None = None,
    ) -> None:
        self.initiative = initiative
        self.dry_run = dry_run
        self.max_tasks = max_tasks
        self.author = author
        self.notify = notify
        self.routing = routing or backends.load_routing()
        self.db_path = db_path
        self.md_path = md_path
        self.state_dir = Path(state_dir or STATE_DIR)
        self.artifact_dir = Path(artifact_dir or ARTIFACT_DIR)
        self.digest_dir = Path(digest_dir or DIGEST_DIR)
        journal.init(db_path, md_path)
        self.shield = shield_lib.Shield(
            rules_path, mode=mode, db_path=db_path, md_path=md_path, halt_dir=halt_dir
        )
        self._action = action_executor or actions.execute
        self._discord = discord  # None means: post to Discord only if the env configures it
        self.max_attempts = int(self.routing.get("reviewer", {}).get("max_attempts", 2))

        slug = re.sub(r"[^a-z0-9]+", "-", Path(initiative.path).stem.lower()).strip("-")
        stamp = time.strftime("%Y%m%dT%H%M%SZ", time.gmtime())
        self.run_id = (prior or {}).get("run_id") or f"{stamp}-{slug or 'run'}"
        self.tasks: list[Task] = [Task(**row) for row in (prior or {}).get("tasks", [])]
        self.usage: dict[str, dict[str, float]] = {
            tier: {"calls": int(row.get("calls", 0)), "usd": float(row.get("usd", 0.0))}
            for tier, row in ((prior or {}).get("usage") or {}).items()
        }
        self.status = "pending"

        self.plan_only = plan_only
        self.project = Path(project) if project else None
        self.place = Path(place) if place else None
        # A caller that owns the build (pipeline.py) publishes after verification itself, so
        # its queue must not fire a publish while the place is still the old one.
        self.defer_gated = defer_gated
        self._orchestrator = orchestrator or self._default("orchestrator")
        # --plan-only never reviews, so it must not demand a tier2 backend at startup.
        self._reviewer = reviewer or (None if plan_only else self._default("reviewer"))
        self._workers = workers or {}

    # ------------------------------------------------------------------ backends
    def _default(self, role: str) -> backends.Backend:
        if self.dry_run:
            return backends.DryBackend(role)
        return backends.backend_for("orchestrator" if role == "orchestrator" else "tier2", self.routing)

    def worker(self, tier: str) -> backends.Backend:
        if tier in self._workers:
            return self._workers[tier]
        if self.dry_run:
            return backends.DryBackend("worker")
        return backends.backend_for(tier, self.routing)

    def model_for(self, tier: str) -> str:
        return backends.route(tier, self.routing).model

    def charge(self, tier: str, prompt: str, reply: str, label: str) -> None:
        """Price one model call and charge it to the department's Shield cap.

        The cap is enforced by Shield. A call is metered after it returns, so when the charge
        would break the cap the cost is still booked, the department is halted and the run
        stops: the ledger shows the overshoot rather than hiding it. Dry runs estimate only.
        """
        route = backends.route(tier, self.routing)
        usd = route.estimate_usd(prompt, reply)
        usage = self.usage.setdefault(tier, {"calls": 0, "usd": 0.0})
        usage["calls"] = int(usage["calls"]) + 1
        usage["usd"] = round(float(usage["usd"]) + usd, 9)
        if self.dry_run or usd <= 0:
            return
        decision = self.shield.evaluate(
            self.initiative.department,
            "model_use",
            usd=usd,
            note=f"{label} via {tier} ({route.model})",
            actor=self.author,
        )
        if decision.allowed:
            return
        if decision.code == "spend_cap_exceeded":
            # The call already ran, so the money is gone: book it before stopping the run.
            # Shield refuses the booking path, so this writes the spend row directly.
            event = journal.log_event(
                "spend_booked_over_cap",
                f"{label}: ${usd:.4f} booked after hitting the cap",
                actor=self.author,
                department=self.initiative.department,
                payload={"run_id": self.run_id, "tier": tier, "usd": usd},
                db_path=self.db_path,
                md_path=self.md_path,
            )
            journal.record_spend(
                self.initiative.department,
                "api_usd",
                usd,
                f"{label} over cap",
                event_id=event["id"],
                db_path=self.db_path,
            )
        raise SpendHalt(f"{label} ({tier}): {decision.code}: {decision.reason}")

    def usage_totals(self) -> dict[str, float]:
        return {
            "calls": sum(int(row["calls"]) for row in self.usage.values()),
            "usd": round(sum(float(row["usd"]) for row in self.usage.values()), 9),
        }

    # ------------------------------------------------------------------- planning
    def plan(self, playbook: str) -> list[Task]:
        prompt = plan_prompt(
            self.initiative, playbook, self.max_tasks, autopilot=self.shield.autopilot
        )
        raw = self._orchestrator.complete(prompt, model=self.model_for("orchestrator"))
        self.charge("orchestrator", prompt, raw, "plan")
        data = _json_block(raw)
        items = data.get("tasks") if isinstance(data, dict) else None
        if not isinstance(items, list) or not items:
            raise PlanError("orchestrator returned no tasks")

        tasks: list[Task] = []
        for index, item in enumerate(items[: self.max_tasks], start=1):
            if not isinstance(item, dict):
                raise PlanError(f"task {index} is not an object")
            title = str(item.get("title", "")).strip()
            if not title:
                raise PlanError(f"task {index} has no title")
            tier = str(item.get("tier", "tier1")).strip().lower()
            if tier not in TASK_TIERS:
                raise PlanError(
                    f"task '{title}' is routed to '{tier}'; routine work must run on "
                    f"{' or '.join(TASK_TIERS)} — the orchestrator never executes tasks"
                )
            gated = item.get("gated_action") or None
            if gated is not None:
                gated = str(gated).strip()
                if gated in self.shield.prohibited_actions:
                    raise PlanError(f"task '{title}' asks for prohibited action '{gated}'")
                if gated not in self.shield.gated_actions:
                    raise PlanError(f"task '{title}' names unknown gated action '{gated}'")
            tasks.append(
                Task(
                    id=f"t{index:02d}",
                    title=title,
                    tier=tier,
                    acceptance=str(item.get("acceptance", "")).strip(),
                    gated_action=gated,
                )
            )

        journal.log_event(
            "overnight_plan",
            f"{len(tasks)} tasks planned for {self.initiative.department}",
            actor=self.author,
            department=self.initiative.department,
            payload={"run_id": self.run_id, "tasks": [t.id for t in tasks]},
            db_path=self.db_path,
            md_path=self.md_path,
        )
        return tasks

    # ------------------------------------------------------------------- reviews
    def review(self, task: Task, playbook: str, artifact: str) -> dict[str, Any]:
        prompt = review_prompt(task, playbook, artifact)
        if self._reviewer is None:
            self._reviewer = self._default("reviewer")
        raw = self._reviewer.complete(prompt, model=self.model_for("reviewer"))
        self.charge("reviewer", prompt, raw, f"review {task.id}")
        try:
            data = _json_block(raw)
        except PlanError:
            return {"verdict": "fail", "failing": ["reviewer output was not valid JSON"], "notes": raw[:200]}
        failing = data.get("failing") or []
        if not isinstance(failing, list):
            failing = [str(failing)]
        verdict = str(data.get("verdict", "fail")).strip().lower()
        return {
            "verdict": "pass" if verdict == "pass" else "fail",
            "failing": [str(line) for line in failing],
            "notes": str(data.get("notes", "")),
        }

    # --------------------------------------------------------------------- tasks
    def _run_task(self, task: Task, playbook: str) -> None:
        artifact = ""
        accepted = False
        for attempt in range(1, self.max_attempts + 1):
            task.attempts = attempt
            prompt = worker_prompt(self.initiative, task, playbook)
            try:
                artifact = self.worker(task.tier).complete(
                    prompt, model=self.model_for(task.tier)
                )
            except backends.BackendError as exc:
                task.status = "escalated"
                task.review = f"worker backend failed: {exc}"
                return
            self.charge(task.tier, prompt, artifact, f"{task.id} attempt {attempt}")
            path = self.artifact_dir / self.run_id / f"{task.id}.md"
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(artifact, encoding="utf-8")
            task.artifact = str(path)

            try:
                verdict = self.review(task, playbook, artifact)
            except backends.BackendError as exc:
                task.status = "escalated"
                task.review = f"reviewer backend failed: {exc}"
                return
            task.review = verdict["notes"]
            if verdict["verdict"] == "pass":
                accepted = True
                break
            journal.log_event(
                "overnight_review",
                f"{task.id} attempt {attempt} rejected: {'; '.join(verdict['failing'])[:200]}",
                actor="reviewer",
                department=self.initiative.department,
                payload={"run_id": self.run_id, "task": task.id},
                db_path=self.db_path,
                md_path=self.md_path,
            )

        if not accepted:
            task.status = "escalated"
            return

        if task.gated_action:
            self._settle_gated_task(task)
        else:
            task.status = "done"

        journal.log_event(
            "overnight_task",
            f"{task.id} {task.status}: {task.title}",
            actor=self.author,
            department=self.initiative.department,
            payload={"run_id": self.run_id, "task": task.id, "tier": task.tier},
            db_path=self.db_path,
            md_path=self.md_path,
        )

    def _settle_gated_task(self, task: Task) -> None:
        """Run or park a gated action according to the Shield policy mode."""
        action = task.gated_action or ""
        decision = self.shield.evaluate(
            self.initiative.department, action, note=task.title, actor=self.author
        )
        if decision.code == "approval_required":
            task.status = "awaiting_approval"
            task.review = f"{task.review}\nblocked by Shield: {decision.code}".strip()
            return
        if not decision.allowed:
            task.status = "escalated"
            task.review = (
                f"{task.review}\nblocked by Shield: {decision.code}: {decision.reason}"
            ).strip()
            return
        if self.defer_gated and action in PLACE_ACTIONS:
            task.status = "deferred"
            task.review = (
                f"{task.review}\ndeferred: the caller publishes after verification"
            ).strip()
            journal.log_event(
                "action_deferred",
                f"{task.id} {action} deferred until after verification",
                actor=self.author,
                department=self.initiative.department,
                payload={"run_id": self.run_id, "task": task.id, "action": action},
                db_path=self.db_path,
                md_path=self.md_path,
            )
            return

        target = str(task.artifact or "")
        if action in PLACE_ACTIONS:
            resolved = self.verified_place()
            if resolved is not None:
                target = str(resolved)
            elif not self.dry_run:
                # A dry run rehearses the publish without a place; a live one must not.
                task.status = "escalated"
                task.review = (
                    f"{task.review}\nno verified place for {action}: point --project at the "
                    "project (its build/ output) or --place at the .rbxlx — overnight writes "
                    "Markdown, it does not build"
                ).strip()
                journal.log_event(
                    "action_unavailable",
                    f"{action}: no verified place for {task.id}",
                    actor=self.author,
                    department=self.initiative.department,
                    payload={"run_id": self.run_id, "task": task.id, "action": action},
                    db_path=self.db_path,
                    md_path=self.md_path,
                )
                return
        try:
            result = self._action(
                action,
                target,
                department=self.initiative.department,
                note=task.title,
                dry_run=self.dry_run,
                db_path=self.db_path,
                md_path=self.md_path,
                author=self.author,
            )
        except actions.ActionError as exc:
            task.status = "escalated"
            task.review = f"{task.review}\naction {action} failed: {exc}".strip()
            return
        task.action = result.as_dict()
        task.status = "done"

    def verified_place(self) -> Path | None:
        """The built place a gated publish uploads, or None when nothing usable is configured.

        overnight writes Markdown and never builds, so an mtime cutoff cannot work here: any
        place it publishes was built by something else (pipeline.py, Studio, a build task).
        `--place` names the exact file and is the precise option; `--project` takes the newest
        `.rbxlx`/`.rbxl` under that project's `build/` output. Either way the file must exist
        and be non-empty.
        """
        if self.place is not None:
            return _usable_place(self.place.expanduser())
        if self.project is None:
            return None
        root = self.project.expanduser()
        build = root / "build"
        return _usable_place(actions.find_place_file(build if build.is_dir() else root))

    # -------------------------------------------------------------------- execute
    def execute(self) -> dict[str, Any]:
        department = self.initiative.department
        self.shield.department_rules(department)  # unknown department is a config error
        halted = self.shield.halt_reason(department)
        if halted:
            raise PlanError(
                f"department '{department}' is halted: {halted} "
                f"(fix the cause, then run `python3 scripts/lead.py resume --department "
                f"{department}`)"
            )

        playbook_path = PLAYBOOK_DIR / f"{department}.md"
        if not playbook_path.exists():
            raise PlanError(f"no playbook for '{department}': {playbook_path}")
        playbook = playbook_path.read_text(encoding="utf-8")

        journal.log_event(
            "overnight_start",
            f"{self.initiative.path} -> {department} (dry_run={self.dry_run})",
            actor=self.author,
            department=department,
            payload={"run_id": self.run_id},
            db_path=self.db_path,
            md_path=self.md_path,
        )

        if not self.dry_run:
            unpriced = [
                tier
                for tier in ("orchestrator", *TASK_TIERS, "reviewer")
                if not backends.route(tier, self.routing).is_priced
            ]
            if unpriced:
                journal.log_event(
                    "spend_pricing_missing",
                    f"no token pricing for {', '.join(unpriced)}; "
                    "model usage will not charge the API cap",
                    actor=self.author,
                    department=department,
                    payload={"run_id": self.run_id, "unpriced": unpriced},
                    db_path=self.db_path,
                    md_path=self.md_path,
                )

        if not self.tasks:
            try:
                self.tasks = self.plan(playbook)
            except SpendHalt as exc:
                return self._stop(f"planning stopped by the spend cap: {exc}")

        if self.plan_only:
            # One live planning call, then stop: no worker, no action, no digest.
            self.status = "planned"
            self._save()
            return {**self.as_dict(), "digest": None}

        for task in self.tasks:
            if task.status != "pending":
                continue
            try:
                self._run_task(task, playbook)
            except SpendHalt as exc:
                task.status = "escalated"
                task.review = f"stopped by the spend cap: {exc}"
                self._save()
                return self._stop(f"{task.id} stopped by the spend cap: {exc}")
            self._save()
            if task.status == "escalated":
                return self._stop(
                    f"{task.id} escalated after {task.attempts} review attempts: {task.title}",
                    task_id=task.id,
                )

        if self.status == "pending":
            blocked = any(t.status in ("awaiting_approval", "escalated") for t in self.tasks)
            self.status = "needs_operator" if blocked else "complete"
        return self._finish()

    def _stop(self, reason: str, *, task_id: str | None = None) -> dict[str, Any]:
        """Halt the queue, journal why, and still write the morning digest."""
        self.status = "halted"
        journal.log_event(
            "overnight_halt",
            reason,
            actor="overnight",
            department=self.initiative.department,
            payload={"run_id": self.run_id, "task": task_id},
            db_path=self.db_path,
            md_path=self.md_path,
        )
        return self._finish()

    def _finish(self) -> dict[str, Any]:
        digest_path = self.write_digest()
        self._save()
        journal.log_event(
            "overnight_digest",
            f"run {self.run_id}: {self.status}",
            actor=self.author,
            department=self.initiative.department,
            payload={"run_id": self.run_id, "digest": str(digest_path)},
            db_path=self.db_path,
            md_path=self.md_path,
        )
        if self.notify:
            self._relay(digest_path)
        return {**self.as_dict(), "digest": str(digest_path)}

    def as_dict(self) -> dict[str, Any]:
        return {
            "run_id": self.run_id,
            "status": self.status,
            "department": self.initiative.department,
            "initiative": self.initiative.path,
            "dry_run": self.dry_run,
            "tasks": [asdict(task) for task in self.tasks],
            "usage": self.usage,
        }

    # -------------------------------------------------------------------- outputs
    def _save(self) -> None:
        self.state_dir.mkdir(parents=True, exist_ok=True)
        (self.state_dir / f"{self.run_id}.json").write_text(
            json.dumps(self.as_dict(), indent=2) + "\n", encoding="utf-8"
        )

    def digest_markdown(self) -> str:
        department = self.initiative.department
        lines = [
            f"# Overnight digest — {self.run_id}",
            "",
            f"- Department: `{department}`",
            f"- Initiative: `{self.initiative.path}`",
            f"- Mode: {'dry run (no model calls)' if self.dry_run else 'live'}",
            f"- Shield: `{self.shield.mode}`"
            + (" (gated actions run automatically)" if self.shield.autopilot else ""),
            f"- Status: **{self.status}**",
            "",
            "| Task | Tier | Status | Attempts |",
            "| --- | --- | --- | --- |",
        ]
        for task in self.tasks:
            title = task.title.replace("|", "\\|")
            lines.append(f"| {task.id} {title} | {task.tier} | {task.status} | {task.attempts} |")

        lines += self._usage_section()
        lines += self._action_section()

        waiting = [t for t in self.tasks if t.status == "awaiting_approval"]
        if waiting:
            lines += [
                "",
                "## Needs your sign-off",
                "",
                "Shield blocked these steps in the unattended run; the gated work itself was "
                "not performed:",
                "",
            ]
            for task in waiting:
                lines += [
                    f"- `{task.gated_action}` — {task.title}",
                    f"  `python3 scripts/lead.py request --department {department} "
                    f'--action {task.gated_action} --summary "{task.title}"`',
                ]

        escalated = [t for t in self.tasks if t.status == "escalated"]
        if escalated:
            lines += ["", "## Escalated (queue stopped)", ""]
            lines += [f"- {t.id} {t.title}: {t.review or 'review failed'}" for t in escalated]

        review_notes = [t for t in self.tasks if t.review]
        if review_notes:
            lines += ["", "## Review notes", ""]
            lines += [f"- {t.id}: {t.review}" for t in review_notes]

        lines += [
            "",
            "## Next",
            "",
            "`python3 scripts/lead.py status` — caps, halts, pending approvals.",
        ]
        if self.status == "halted":
            lines.append(
                f"`python3 scripts/lead.py resume --department {department}` — clear the halt "
                "once the cause is fixed."
            )
        lines.append("")
        return "\n".join(lines)

    def _action_section(self) -> list[str]:
        executed = [t for t in self.tasks if t.action]
        if not executed:
            return []
        lines = [
            "",
            "## Executed actions",
            "",
            "Shield allowed these in autopilot and the runner performed them:",
            "",
            "| Task | Action | Outcome |",
            "| --- | --- | --- |",
        ]
        for task in executed:
            result = task.action or {}
            detail = str(result.get("detail", "")).replace("|", "\\|")
            lines.append(f"| {task.id} | `{result.get('action', task.gated_action)}` | {detail} |")
        return lines

    def _usage_section(self) -> list[str]:
        if not self.usage:
            return []
        totals = self.usage_totals()
        lines = [
            "",
            "## Model usage",
            "",
            "| Route | Calls | Est. USD |",
            "| --- | --- | --- |",
        ]
        for tier in sorted(self.usage):
            row = self.usage[tier]
            lines.append(f"| {tier} | {int(row['calls'])} | ${float(row['usd']):.4f} |")
        lines.append(f"| **total** | {int(totals['calls'])} | ${totals['usd']:.4f} |")

        summary = self.shield.spend_summary(self.initiative.department)
        lines += [
            "",
            f"`{self.initiative.department}` this month: "
            f"${summary['monthly_api_usd']:.4f} of ${summary['monthly_api_usd_cap']:.2f} "
            f"({summary['monthly_api_usd_remaining']:.4f} left). Every figure above is an "
            "estimate booked to the spend ledger, not an invoice.",
        ]
        if summary["halted"]:
            lines += ["", f"Department halted: {summary['halted']}"]
        if self.dry_run:
            lines += ["", "Dry run: estimates only, nothing was charged."]
        elif totals["usd"] <= 0:
            lines += [
                "",
                "No token pricing is configured (`config/routing_config.json` → `pricing`), so "
                "these calls were not charged against the API cap.",
            ]
        return lines

    def write_digest(self) -> Path:
        self.digest_dir.mkdir(parents=True, exist_ok=True)
        path = self.digest_dir / f"{self.run_id}.md"
        path.write_text(self.digest_markdown(), encoding="utf-8")
        return path

    def _relay(self, digest_path: Path) -> None:
        self._relay_webhook(digest_path)
        self._relay_discord(digest_path)

    def _relay_discord(self, digest_path: Path) -> None:
        """Post the digest into the run's thread in its department channel.

        A Discord problem must never fail an overnight run, and an unconfigured bot stays
        silent instead of writing failure events every night.
        """
        client = self._discord
        if client is None:
            if not discord_bot.configured():
                return
            client = discord_bot.Discord()
        try:
            result = client.post_digest(
                digest_path,
                department=self.initiative.department,
                run_id=self.run_id,
            )
        except discord_bot.DiscordError as exc:
            journal.log_event(
                "digest_relay_failed",
                f"discord: {exc}"[:300],
                actor="overnight",
                department=self.initiative.department,
                db_path=self.db_path,
                md_path=self.md_path,
            )
            return
        thread = result.get("thread_id")
        journal.log_event(
            "digest_relayed",
            f"digest {digest_path.name} posted to Discord"
            + (f" thread {thread}" if thread else ""),
            actor="overnight",
            department=self.initiative.department,
            payload={
                "channel": "discord",
                "thread_id": thread,
                "messages": len(result.get("message_ids") or []),
            },
            db_path=self.db_path,
            md_path=self.md_path,
        )

    def _relay_webhook(self, digest_path: Path) -> None:
        webhook = os.environ.get("LEAD_DISCORD_WEBHOOK", "").strip()
        if not webhook:
            return
        text = digest_path.read_text(encoding="utf-8")[:1800]
        request = urllib.request.Request(
            webhook,
            data=json.dumps({"content": text}).encode("utf-8"),
            headers={"Content-Type": "application/json"},
        )
        try:
            urllib.request.urlopen(request, timeout=10).read()
        except (urllib.error.URLError, OSError) as exc:
            journal.log_event(
                "digest_relay_failed",
                f"{type(exc).__name__}: {exc}",
                actor="overnight",
                department=self.initiative.department,
                db_path=self.db_path,
                md_path=self.md_path,
            )
            return
        journal.log_event(
            "digest_relayed",
            f"digest {digest_path.name} posted to the operator webhook",
            actor="overnight",
            department=self.initiative.department,
            db_path=self.db_path,
            md_path=self.md_path,
        )


# --------------------------------------------------------------------------- CLI
def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="overnight", description="Run one initiative through the unattended Lead loop"
    )
    parser.add_argument("--db", help="override ledger database path")
    parser.add_argument("--md", help="override Markdown mirror path")
    parser.add_argument("--halt-dir", help="override halt-marker directory")
    parser.add_argument("--rules", help="override shield rules path")
    parser.add_argument(
        "--mode",
        choices=("autopilot", "strict"),
        help="override the Shield policy mode from config/shield_rules.json",
    )
    sub = parser.add_subparsers(dest="command", required=True)

    run = sub.add_parser("run", help="plan, delegate, review and digest one initiative")
    run.add_argument("initiative")
    run.add_argument("--dry-run", action="store_true", help="use deterministic backends")
    run.add_argument("--max-tasks", type=int, default=6)
    run.add_argument("--author", default="overnight")
    run.add_argument("--no-notify", action="store_true", help="skip the Discord digest relay")
    run.add_argument(
        "--plan-only",
        action="store_true",
        help="print the validated task queue and stop before any worker runs",
    )
    run.add_argument(
        "--project", help="project whose newest build/ place a gated publish uploads"
    )
    run.add_argument("--place", help="explicit .rbxlx/.rbxl for a gated publish")

    resume = sub.add_parser("resume", help="continue a saved run")
    resume.add_argument("run_id")
    resume.add_argument("--dry-run", action="store_true")
    resume.add_argument("--no-notify", action="store_true")
    resume.add_argument(
        "--project", help="project whose newest build/ place a gated publish uploads"
    )
    resume.add_argument("--place", help="explicit .rbxlx/.rbxl for a gated publish")
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    state_dir = STATE_DIR
    try:
        if args.command == "resume":
            state_path = state_dir / f"{args.run_id}.json"
            if not state_path.exists():
                print(f"no saved run: {state_path}", file=sys.stderr)
                return EXIT_CONFIG
            prior = json.loads(state_path.read_text(encoding="utf-8"))
            # The saved state carries the queue; the brief is re-read for worker prompts.
            initiative = load_initiative(prior["initiative"])
            runner = Runner(
                initiative,
                dry_run=args.dry_run or bool(prior.get("dry_run")),
                notify=not args.no_notify,
                project=args.project,
                place=args.place,
                prior=prior,
                db_path=args.db,
                md_path=args.md,
                halt_dir=args.halt_dir,
                rules_path=args.rules,
                mode=args.mode,
            )
        else:
            initiative = load_initiative(args.initiative)
            runner = Runner(
                initiative,
                dry_run=args.dry_run,
                max_tasks=args.max_tasks,
                author=args.author,
                plan_only=args.plan_only,
                project=args.project,
                place=args.place,
                notify=not args.no_notify,
                db_path=args.db,
                md_path=args.md,
                halt_dir=args.halt_dir,
                rules_path=args.rules,
                mode=args.mode,
            )
        result = runner.execute()
    except (PlanError, backends.BackendError, shield_lib.ShieldConfigError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return EXIT_CONFIG

    if result["status"] == "planned":
        print(
            json.dumps(
                {k: result[k] for k in ("run_id", "status", "tasks", "usage")}, indent=2
            )
        )
        return EXIT_OK
    print(json.dumps({k: result[k] for k in ("run_id", "status", "digest")}, indent=2))
    return EXIT_OK if result["status"] == "complete" else EXIT_NEEDS_OPERATOR


if __name__ == "__main__":
    env.load()
    raise SystemExit(main())
