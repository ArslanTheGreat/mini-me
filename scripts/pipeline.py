#!/usr/bin/env python3
"""Document in, built and verified Roblox place out — the whole chain, unattended.

    intake -> research -> plan (orchestrator) -> workers -> reviewer
    -> materialize -> rojo build + strict Luau check + specs
    -> playtest + direct Studio MCP Play-mode capture (Windows)
    -> fix cycle -> publish (Shield autopilot)

Each stage journals to the same ledger as the rest of the system. Model calls inside the
plan stage are charged to the department's API cap by ``overnight.Runner``; a cap halt stops
the pipeline instead of overspending.

Examples
--------
    python3 scripts/pipeline.py run proposal.pdf --department roblox --dry-run
    python3 scripts/pipeline.py run initiatives/hidden-gems.md --playtest --publish
    python3 scripts/pipeline.py run initiatives/hidden-gems.md --skip-research --iterations 1

Exit codes: 0 complete, 3 stopped (needs a human, a tool, or a visual review), 2 config error.
"""

from __future__ import annotations

import argparse
import json
import os
import re
import shlex
import subprocess
import sys
import time
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

import overnight  # noqa: E402
from lib import actions, discord_bot, env, journal, luau_cloud, roblox  # noqa: E402
from lib.threads import (  # noqa: E402
    short_topic,
    thread_name as run_thread_name,
    title_from_slug,
)

EXIT_OK = 0
EXIT_CONFIG = 2
EXIT_STOPPED = 3

INITIATIVE_DIR = ROOT / "initiatives"
RESEARCH_DIR = ROOT / "research"
FEATURE_RESEARCH_DIR = RESEARCH_DIR / "features"
DIGEST_DIR = ROOT / "digests"
WORK_DIR = ROOT / "state" / "pipeline"
PROJECTS_DIR = ROOT / "projects"
PLAYTEST_PS1 = ROOT / "scripts" / "playtest" / "run_playtest.ps1"
REVIEW_CLI = ROOT / "scripts" / "playtest" / "review_captures.py"
MCP_CLI = ROOT / "scripts" / "playtest" / "mcp_playtest.py"
MCP_CAPTURE_CLI = ROOT / "scripts" / "playtest" / "studio_mcp_capture.py"
BUILD_SHOT_CLI = ROOT / "scripts" / "playtest" / "build_shot.py"
EVIDENCE_LIMIT = 12_000
MEDIA_SUFFIXES = {".png", ".jpg", ".jpeg", ".gif", ".webp", ".mp4", ".webm", ".mov"}
MAX_MEDIA = 4
PROGRESS_LINES = 12


class PipelineError(Exception):
    """A stage cannot continue; the message is the operator-facing reason."""


def slugify(text: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")


def media_candidates(directory: Path) -> list[Path]:
    """Stills first, then clips, from a playtest's capture directory."""
    if not directory.is_dir():
        return []
    files = [
        path
        for path in directory.iterdir()
        if path.is_file() and path.suffix.lower() in MEDIA_SUFFIXES
    ]
    clips = {".mp4", ".webm", ".mov"}
    return (
        sorted(path for path in files if path.suffix.lower() not in clips)
        + sorted(path for path in files if path.suffix.lower() in clips)
    )[:MAX_MEDIA]


def _suite(*args: str, timeout: int = 3600, cwd: Path | None = None) -> subprocess.CompletedProcess:
    return subprocess.run(
        [sys.executable, *args], cwd=str(cwd or ROOT), capture_output=True, text=True, timeout=timeout
    )


def looks_like_initiative(path: Path) -> bool:
    if path.suffix.lower() not in (".md", ".txt"):
        return False
    try:
        return path.read_text(encoding="utf-8", errors="replace").lstrip().startswith("---")
    except OSError:
        return False


class Pipeline:
    def __init__(
        self,
        *,
        department: str = "roblox",
        slug: str | None = None,
        dry_run: bool = False,
        project: Path | None = None,
        work_dir: Path | None = None,
        digests: Path | None = None,
        trends_limit: int = 30,
        max_tasks: int = 8,
        iterations: int = 2,
        publish: bool = False,
        inspect_published: bool = True,
        playtest: bool = False,
        skip_research: bool = False,
        playtest_mode: str = "auto",
        playtest_cmd: str | None = None,
        playtest_minutes: int = 3,
        mode: str | None = None,
        notify: bool = False,
        db_path: str | Path | None = None,
        md_path: str | Path | None = None,
        halt_dir: str | Path | None = None,
        rules_path: str | Path | None = None,
        author: str = "pipeline",
        discord: Any | None = None,
    ) -> None:
        self.department = department
        self.slug = slug
        self.dry_run = dry_run
        self.project = Path(project).expanduser() if project else None
        self.work_dir = Path(work_dir).expanduser() if work_dir else WORK_DIR
        self.digests = Path(digests).expanduser() if digests else DIGEST_DIR
        self.trends_limit = trends_limit
        self.max_tasks = max_tasks
        self.iterations = max(1, iterations)
        self.publish = publish
        self.inspect_published = inspect_published
        self.playtest = playtest
        self.skip_research = skip_research
        self.playtest_mode = playtest_mode
        self.playtest_cmd = playtest_cmd
        self.playtest_minutes = playtest_minutes
        self.mode = mode
        self.notify = notify
        self.db_path = db_path
        self.md_path = md_path
        self.halt_dir = halt_dir
        self.rules_path = rules_path
        self.author = author
        self._discord_client = discord
        self._thread_id: str | None = None
        self._thread_name: str | None = None
        self._progress_id: str | None = None
        self._progress_lines: list[str] = []
        self.run_id: str | None = None
        self.title: str | None = None
        self.topic: str | None = None

        self.stages: list[dict[str, Any]] = []
        self.status = "running"
        self.reason = ""
        self.deferred_actions: list[str] = []
        self.publish_outcome: str | None = None
        self.publish_version: int | None = None
        self._halt_posted = False

    # ------------------------------------------------------------------ journal
    def note(self, stage: str, summary: str, **payload: Any) -> None:
        self.stages.append({"stage": stage, "summary": summary})
        journal.log_event(
            f"pipeline_{stage}",
            summary,
            actor=self.author,
            department=self.department,
            payload=payload or None,
            db_path=self.db_path,
            md_path=self.md_path,
        )

    # ------------------------------------------------------------------ discord
    def _discord(self) -> Any | None:
        """The configured client, or None to stay quiet. Never raises."""
        if self._discord_client is not None:
            return self._discord_client
        if not discord_bot.configured():
            return None
        try:
            self._discord_client = discord_bot.Discord()
        except discord_bot.DiscordError as exc:
            journal.log_event(
                "discord_notify_failed",
                f"client: {exc}"[:300],
                actor=self.author,
                department=self.department,
                db_path=self.db_path,
                md_path=self.md_path,
            )
            return None
        return self._discord_client

    def thread_name(self) -> str:
        """A thread name that says what the run is about, not just how it is numbered.

        "Hidden Gems — map details · 05:50:18 UTC" is readable in a channel list of ten
        threads; "20261207T054547Z-hidden-gems" is not. The time keeps two runs apart, down to
        the second so two runs started in the same minute still differ.
        """
        if self._thread_name is None:
            title = self.title or title_from_slug(self.slug or "pipeline")
            self._thread_name = run_thread_name(
                title, self.topic, stamp=time.strftime("%H:%M:%S", time.gmtime())
            )
        return self._thread_name

    def _run_thread(self, client: Any) -> str:
        """Open the run's thread on first use and reuse it for every later post."""
        if self._thread_id is None:
            self._thread_id = client.open_thread(self.department, self.thread_name())
        return self._thread_id

    def progress(self, line: str) -> None:
        """Keep one progress message per run, edited in place as stages complete.

        One edited message reads as a live status line rather than a stream of alerts, and it
        stays at the top of the thread instead of being buried by later posts.
        """
        stamp = time.strftime("%H:%M:%SZ", time.gmtime())
        self._progress_lines.append(f"{stamp} · {line}")
        self._progress_lines = self._progress_lines[-PROGRESS_LINES:]
        state = "in progress" if self.status == "running" else self.status
        text = "\n".join(
            [f"**Run `{self.thread_name()}` — {state}**", ""]
            + [f"- {item}" for item in self._progress_lines]
        )[: discord_bot.MESSAGE_LIMIT]
        if self.dry_run:
            journal.log_event(
                "discord_skipped",
                "progress not posted in a dry run",
                actor=self.author,
                department=self.department,
                payload={"line": line},
                db_path=self.db_path,
                md_path=self.md_path,
            )
            return
        client = self._discord()
        if client is None:
            return
        try:
            thread = self._run_thread(client)
            if self._progress_id is None:
                message = client.send(thread, text)
                self._progress_id = str(message.get("id") or "") or None
            else:
                client.edit_message(thread, self._progress_id, text)
        except discord_bot.DiscordError as exc:
            journal.log_event(
                "discord_notify_failed",
                f"progress: {exc}"[:300],
                actor=self.author,
                department=self.department,
                db_path=self.db_path,
                md_path=self.md_path,
            )
            self._progress_id = None  # a deleted message must not block later updates
            return
        journal.log_event(
            "discord_progress",
            "progress message updated",
            actor=self.author,
            department=self.department,
            payload={"thread": thread, "lines": len(self._progress_lines)},
            db_path=self.db_path,
            md_path=self.md_path,
        )

    def post_discord(self, kind: str, text: str, *, post_text: bool = False) -> None:
        """Post into the run's own thread; a Discord problem never fails the pipeline.

        One thread per run keeps the department channel readable: the verdict, publish
        result, halt and full report of a run all land in the same conversation.
        """
        if self.dry_run:
            journal.log_event(
                "discord_skipped",
                f"{kind} not posted in a dry run",
                actor=self.author,
                department=self.department,
                payload={"kind": kind},
                db_path=self.db_path,
                md_path=self.md_path,
            )
            return
        client = self._discord()
        if client is None:
            return
        try:
            thread = self._run_thread(client)
            if post_text:
                result = client.post_text(self.department, text, thread_id=thread)
            else:
                result = client.alert(self.department, text, kind=kind, thread_id=thread)
        except discord_bot.DiscordError as exc:
            journal.log_event(
                "discord_notify_failed",
                f"{kind}: {exc}"[:300],
                actor=self.author,
                department=self.department,
                payload={"kind": kind},
                db_path=self.db_path,
                md_path=self.md_path,
            )
            return
        journal.log_event(
            "discord_notified",
            f"{kind} posted to the run thread",
            actor=self.author,
            department=self.department,
            payload={
                "kind": kind,
                "thread": thread,
                "messages": len(result.get("message_ids") or []),
            },
            db_path=self.db_path,
            md_path=self.md_path,
        )

    def post_media(self, caption: str, paths: list[Path]) -> None:
        """Attach screenshots or a clip of the build to the run thread.

        Media is whatever the playtest backend actually wrote; when there is none, nothing is
        posted and the verdict text stands on its own.
        """
        if self.dry_run:
            journal.log_event(
                "discord_skipped",
                "media not posted in a dry run",
                actor=self.author,
                department=self.department,
                payload={"files": [path.name for path in paths]},
                db_path=self.db_path,
                md_path=self.md_path,
            )
            return
        client = self._discord()
        if client is None:
            return
        try:
            thread = self._run_thread(client)
            result = client.post_media(
                self.department, paths, caption=caption, thread_id=thread
            )
        except discord_bot.DiscordError as exc:
            journal.log_event(
                "discord_notify_failed",
                f"media: {exc}"[:300],
                actor=self.author,
                department=self.department,
                db_path=self.db_path,
                md_path=self.md_path,
            )
            return
        journal.log_event(
            "discord_notified",
            "media posted to the run thread",
            actor=self.author,
            department=self.department,
            payload={
                "thread": thread,
                "posted": result.get("posted") or [],
                "skipped": result.get("skipped") or [],
            },
            db_path=self.db_path,
            md_path=self.md_path,
        )

    def announce_report(self, summary: dict[str, Any]) -> None:
        try:
            text = Path(summary["report"]).read_text(encoding="utf-8")
        except (OSError, KeyError):
            return
        self.post_discord("info", text, post_text=True)

    # ------------------------------------------------------------------- intake
    def intake(self, source: Path) -> Path:
        if looks_like_initiative(source):
            self.note("intake", f"using existing initiative {source.name}", path=str(source))
            return source
        slug = self.slug or slugify(source.stem)
        target = INITIATIVE_DIR / f"{slug}.md"
        if target.exists():
            self.note("intake", f"reusing {target.relative_to(ROOT)}", path=str(target))
            return target
        result = _suite(
            "scripts/intake.py", "doc", str(source), "--department", self.department,
            "--slug", slug, "--out", str(target),
        )
        if result.returncode != 0 or not target.exists():
            raise PipelineError(f"intake failed: {(result.stderr or result.stdout).strip()[:400]}")
        self.note("intake", f"{source.name} -> {target.relative_to(ROOT)}", path=str(target))
        return target

    # ----------------------------------------------------------------- research
    def research(self, initiative: Path) -> Path:
        if self.skip_research:
            self.note("research_skipped", "--skip-research: planning from the brief alone")
            return initiative
        slug = self.slug or slugify(initiative.stem)
        out = RESEARCH_DIR / f"{slug}.md"
        if out.exists():
            self.note("research", f"reusing {out.relative_to(ROOT)}", path=str(out))
        else:
            result = _suite(
                "scripts/research.py", "brief", "--initiative", str(initiative),
                "--out", str(out), "--limit", str(self.trends_limit),
                "--department", self.department,
            )
            if result.returncode != 0 or not out.exists():
                # Research is evidence, not a dependency: a network outage must not block
                # a build that is otherwise funded and ready. The digest still says so.
                self.note(
                    "research_failed",
                    f"research unavailable: {(result.stderr or result.stdout).strip()[:300]}",
                )
                return initiative
            self.note("research", f"evidence brief at {out.relative_to(ROOT)}", path=str(out))
        feature_evidence = self.feature_research(initiative, slug)
        return self.planning_initiative(initiative, out, feature_evidence)

    def feature_research(self, initiative: Path, slug: str) -> Path | None:
        """Refresh the per-feature sources when this initiative has a feature config.

        The market brief answers "is this concept interesting?". This stage answers the
        build question: for each feature, what do comparable Roblox games, open repositories
        and videos show? It runs every time the pipeline reaches research, not only on the
        first build, because a feature that changed needs fresh references.
        """
        config = FEATURE_RESEARCH_DIR / f"{slug}.json"
        if not config.exists():
            return None
        out = FEATURE_RESEARCH_DIR / f"{slug}.md"
        # A stale report from a previous run must not stand in for this run's evidence.
        out.unlink(missing_ok=True)
        result = _suite(
            "scripts/research.py", "features", "--config", str(config),
            "--out", str(out), "--limit", str(min(5, self.trends_limit)),
        )
        if not out.exists():
            self.note(
                "feature_research_failed",
                f"feature research unavailable: {(result.stderr or result.stdout).strip()[:300]}",
            )
            return None
        if result.returncode != 0:
            # Exit 3 means the report was written but every source was empty. Keep the
            # report for its explicit gaps, but do not call the stage a success.
            shown = out.relative_to(ROOT) if out.is_relative_to(ROOT) else out
            self.note(
                "feature_research_incomplete",
                f"per-feature gaps at {shown}: "
                f"{(result.stderr or result.stdout).strip()[:300]}",
                path=str(out),
            )
            return out
        self.note(
            "feature_research",
            f"per-feature evidence at {out.relative_to(ROOT)}",
            path=str(out),
        )
        return out

    def planning_initiative(
        self, initiative: Path, evidence: Path, feature_evidence: Path | None = None
    ) -> Path:
        """The initiative the orchestrator reads: original brief plus collected evidence."""
        slug = self.slug or slugify(initiative.stem)
        text = initiative.read_text(encoding="utf-8")
        sections: list[str] = []
        for label, path in (
            ("Market evidence", evidence),
            ("Per-feature evidence", feature_evidence),
        ):
            if path is None:
                continue
            content = path.read_text(encoding="utf-8")
            clipped = content[:EVIDENCE_LIMIT]
            note = (
                f"\n\n> Truncated here; the full document is at "
                f"`{path.relative_to(ROOT) if path.is_relative_to(ROOT) else path}`.\n"
                if len(content) > EVIDENCE_LIMIT
                else "\n"
            )
            sections += [f"### {label}\n", clipped + note]
        body = (
            text.rstrip()
            + "\n\n## Research evidence (collected automatically)\n\n"
            + "Use these findings when planning. Cite the URL for any claim you repeat; do not\n"
            + "invent numbers that are not in this evidence.\n\n"
            + "\n".join(sections)
        )
        path = self.work_dir / slug / f"{slug}.md"
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(body, encoding="utf-8")
        self.note("research", f"planning brief prepared ({len(body)} chars)", path=str(path))
        return path

    # --------------------------------------------------------------- plan+build
    def build_queue(self, initiative: Path, iteration: int) -> dict[str, Any]:
        runner = overnight.Runner(
            overnight.load_initiative(initiative),
            dry_run=self.dry_run,
            max_tasks=self.max_tasks,
            author=self.author,
            notify=self.notify,
            mode=self.mode,
            db_path=self.db_path,
            md_path=self.md_path,
            halt_dir=self.halt_dir,
            rules_path=self.rules_path,
            # The pipeline publishes only after verify(), so a planned publish task must not
            # fire (or halt the queue) while the build is still the previous iteration's.
            defer_gated=True,
            state_dir=self.work_dir / "runs",
            artifact_dir=self.work_dir / "artifacts",
            digest_dir=self.digests,
        )
        result = runner.execute()
        self.run_id = result["run_id"]
        if not self.topic:
            # What the run is about, for the thread name: the plan's first task.
            self.topic = short_topic(
                next(
                    (
                        str(task.get("title"))
                        for task in result.get("tasks") or []
                        if task.get("title")
                    ),
                    "",
                )
            )
        self.note(
            "plan",
            f"iteration {iteration}: {len(runner.tasks)} tasks, run {result['run_id']} -> {result['status']}",
            run_id=result["run_id"],
            digest=result["digest"],
            tasks=[{"id": t.id, "tier": t.tier, "status": t.status} for t in runner.tasks],
            usage=runner.usage,
        )
        return result

    def record_deferred(self, result: dict[str, Any]) -> None:
        """Note gated actions the queue left for after verification, and say so up front.

        A plan that asks to publish is deferred rather than halted, but the run should not
        look like it published: the stage is named now and its real outcome reported later.
        """
        deferred = [
            str(task.get("gated_action"))
            for task in result.get("tasks") or []
            if task.get("status") == "deferred" and task.get("gated_action")
        ]
        if not deferred:
            return
        self.deferred_actions = deferred
        names = ", ".join(f"`{name}`" for name in deferred)
        self.note("deferred_action", f"{names} deferred until after verification")
        self.progress(f"planned {names} deferred until after verification")

    # --------------------------------------------------------------- materialize
    def project_dir(self, title: str | None) -> Path:
        if self.project:
            return self.project.resolve()
        slug = self.slug or slugify(title or "roblox-game")
        return (PROJECTS_DIR / slug).resolve()

    def materialize(self, result: dict[str, Any], project: Path, title: str | None) -> list[Path]:
        if not (project / "default.project.json").is_file():
            roblox.scaffold(project, title or "Roblox Prototype")
            self.note("scaffold", f"Rojo project at {project}", path=str(project))
        written: list[Path] = []
        prose = 0
        for task in result["tasks"]:
            artifact = task.get("artifact")
            if task.get("status") != "done" or not artifact or not Path(artifact).is_file():
                continue
            text = Path(artifact).read_text(encoding="utf-8")
            if "-- file:" not in text:
                # Specs, notes and dry-run placeholders are prose on purpose; not an error.
                prose += 1
                continue
            try:
                written.extend(roblox.materialize(text, project))
            except roblox.ArtifactError as exc:
                self.note("materialize_failed", f"{task['id']}: {exc}", task=task["id"])
        summary = f"{len(written)} Luau file(s) written into {project.name}"
        if prose:
            summary += f" ({prose} artifact(s) had no code blocks)"
        self.note(
            "materialize",
            summary,
            files=[str(path.relative_to(project)) for path in written],
        )
        return written

    # -------------------------------------------------------------------- verify
    def verify(self, project: Path) -> roblox.Verification | None:
        try:
            verification = roblox.verify(project)
        except roblox.ToolMissing as exc:
            self.status = "stopped"
            self.reason = str(exc)
            self.note("verify_unavailable", str(exc))
            return None
        except roblox.ArtifactError as exc:
            self.status = "stopped"
            self.reason = str(exc)
            self.note("verify_failed", str(exc))
            return None
        for item in verification.results:
            self.note(
                "verify" if item.ok else "verify_failed",
                f"{item.tool}: {'ok' if item.ok else 'failed'}",
                detail=item.detail(limit=400),
            )
        return verification

    # ------------------------------------------------------------------ playtest
    def place_file(self, project: Path) -> Path | None:
        builds = sorted((project / "build").glob("*.rbxl*"), key=lambda p: p.stat().st_mtime)
        return builds[-1] if builds else None

    def capture_build(self, project: Path) -> Path | None:
        """One edit-mode screenshot of the built place, when an MCP client can take it.

        Verification says the place compiles, not what it looks like, so runs without a
        playtest still leave a picture in the thread. Studio is the only thing that can render
        a `.rbxlx`, which is why this goes through the same MCP client the playtest uses; with
        no client the run simply goes without, and says so in the journal.
        """
        if self.dry_run:
            return None
        if not os.environ.get("LEAD_MCP_PLAYTEST_CMD", "").strip():
            self.note(
                "build_shot_skipped",
                "no MCP client: set LEAD_MCP_PLAYTEST_CMD for build screenshots",
            )
            return None
        place = self.place_file(project)
        if place is None:
            return None
        out = project / "captures"
        out.mkdir(parents=True, exist_ok=True)
        proc = _suite(str(BUILD_SHOT_CLI), str(place), "--out", str(out), timeout=1800)
        if proc.returncode != 0:
            detail = (proc.stderr or proc.stdout or "").strip()[-300:]
            self.note("build_shot_skipped", detail or f"exit {proc.returncode}")
            return None
        # The script prints the file it accepted; trust that rather than a fixed name, and
        # require it to be a fresh, non-empty file so a stale capture cannot be posted.
        printed = [line.strip() for line in (proc.stdout or "").splitlines() if line.strip()]
        shot = Path(printed[-1]) if printed else None
        if shot is None or not shot.is_file() or shot.stat().st_size <= 0:
            self.note("build_shot_skipped", "the client reported success but wrote no image")
            return None
        where = shot.relative_to(project) if shot.is_relative_to(project) else shot
        self.note("build_shot", f"screenshot at {where}", path=str(shot))
        return shot

    def resolve_playtest_backend(self) -> str | None:
        """Which playtest path this host can actually run.

        `capture` is the direct Studio MCP Play-mode client (start, walk, mine, save PNGs);
        `mcp` is the older prompt-wrapper path; `harness` is the ffmpeg edit recorder and
        frame-review fallback. On Windows `capture` is the default because it is the only
        backend that starts a playtest and writes the screenshots itself.
        """
        if self.playtest_mode in ("capture", "mcp", "harness"):
            return self.playtest_mode
        if self.playtest_cmd:
            return "harness"
        if os.name == "nt":
            return "capture"
        if os.environ.get("LEAD_MCP_PLAYTEST_CMD", "").strip():
            return "mcp"
        return None

    def run_playtest(self, project: Path) -> dict[str, Any] | None:
        if not self.playtest:
            self.note("playtest_skipped", "playtest not requested (--playtest)")
            return None
        place = self.place_file(project)
        if place is None:
            self.note("playtest_skipped", "no built place to play")
            return None
        backend = self.resolve_playtest_backend()
        if backend is None:
            # No Studio here and no MCP client: say so instead of inventing a pass.
            self.note(
                "playtest_unavailable",
                "no playtest backend: set LEAD_MCP_PLAYTEST_CMD (Studio MCP client) "
                "or run on a Windows machine with Studio + ffmpeg",
            )
            return None
        # Each attempt gets a fresh directory. Otherwise a failed run that writes no new PNG
        # would still post the previous run's screenshots as if they were current evidence.
        stamp = slugify(self.run_id or self.slug or "playtest")
        out = project / "captures" / f"{stamp}-{time.time_ns()}"
        out.mkdir(parents=True, exist_ok=True)
        if backend == "capture":
            return self._playtest_capture(place, out)
        if backend == "mcp":
            return self._playtest_mcp(place, out)
        return self._playtest_harness(place, out)

    def _playtest_capture(self, place: Path, out: Path) -> dict[str, Any]:
        argv = [
            sys.executable, str(MCP_CAPTURE_CLI), "--place", str(place),
            "--out", str(out), "--startup-wait", "8", "--timeout", "120",
        ]
        studio = os.environ.get("LEAD_STUDIO_NAME", "").strip()
        if studio:
            argv += ["--studio", studio]
        return self._playtest_run(argv, out, "Studio MCP capture", "playtest-report.json")

    def _playtest_mcp(self, place: Path, out: Path) -> dict[str, Any]:
        playbook = ROOT / "playbooks" / f"{self.department}.md"
        argv = [
            sys.executable, str(MCP_CLI), str(place), "--out", str(out),
            "--minutes", str(self.playtest_minutes), "--keep-prompt",
        ]
        if playbook.is_file():
            argv += ["--playbook", str(playbook)]
        return self._playtest_run(argv, out, "Studio MCP")

    def _playtest_harness(self, place: Path, out: Path) -> dict[str, Any]:
        if os.name == "nt" and not self.playtest_cmd:
            argv = [
                "powershell", "-ExecutionPolicy", "Bypass", "-File", str(PLAYTEST_PS1),
                "-PlacePath", str(place), "-OutDir", str(out),
                "-Minutes", str(self.playtest_minutes),
            ]
        else:
            argv = [
                part.replace("{place}", str(place)).replace("{out}", str(out))
                for part in shlex.split(self.playtest_cmd or "")
            ]
        recorded = self._run_playtest_command(argv, "recorder")
        if recorded is None:
            return {"verdict": "error", "failing": ["the recorder could not start"]}
        manifest = out / "manifest.json"
        if not manifest.exists():
            return {"verdict": "error", "failing": ["no manifest.json produced"]}
        review = _suite(
            str(REVIEW_CLI), str(manifest), "--out", str(out / "review-request.md"),
            "--emit", str(out / "review.json"),
        )
        return self._verdict(out, review.returncode, review.stdout, review.stderr, "frame review")

    def _run_playtest_command(self, argv: list[str], label: str):
        try:
            proc = subprocess.run(argv, capture_output=True, text=True, timeout=3600)
        except (OSError, subprocess.TimeoutExpired) as exc:
            self.note("playtest_failed", f"{label}: {type(exc).__name__}: {exc}"[:300])
            return None
        self.note(
            "playtest",
            f"{label} exit {proc.returncode}",
            stdout=(proc.stdout or "")[-600:],
            stderr=(proc.stderr or "")[-600:],
        )
        return proc

    def _playtest_run(
        self, argv: list[str], out: Path, label: str, verdict_file: str = "review.json"
    ) -> dict[str, Any]:
        proc = self._run_playtest_command(argv, label)
        if proc is None:
            return {"verdict": "error", "failing": [f"{label} could not start"]}
        return self._verdict(
            out, proc.returncode, proc.stdout, proc.stderr, label, verdict_file=verdict_file
        )

    def _verdict(
        self,
        out: Path,
        code: int,
        stdout: str,
        stderr: str,
        label: str,
        verdict_file: str = "review.json",
    ) -> dict[str, Any]:
        """Exit code decides; a review/report file only fills in the detail."""
        verdict: dict[str, Any] = {"verdict": "unreviewed", "failing": [], "notes": ""}
        report_ok: bool | None = None
        path = out / verdict_file
        if path.exists():
            try:
                loaded = json.loads(path.read_text(encoding="utf-8"))
                if isinstance(loaded, dict):
                    verdict.update(loaded)
                    if isinstance(loaded.get("ok"), bool):
                        report_ok = loaded["ok"]
            except json.JSONDecodeError:
                pass
        verdict["verdict"] = {0: "pass", 1: "fail", 3: "needs_review"}.get(code, "error")
        if verdict_file == "playtest-report.json":
            # The direct client's report carries its own reasons and evidence. Keep the
            # exit code authoritative, but surface the specific walk/mine/console failure.
            if not path.exists():
                verdict["verdict"] = "needs_review"
                verdict["failing"] = ["the capture client exited 0 but wrote no playtest-report.json"]
            elif report_ok is False:
                verdict["verdict"] = "needs_review"
            if not verdict.get("failing") and not verdict.get("error"):
                verdict["failing"] = []
            if verdict.get("error"):
                verdict["failing"] = [str(verdict["error"])]
            for key in (
                "gems_before",
                "gems_after",
                "equipped_ok",
                "miner_ok",
                "mining_verified",
                "miner",
            ):
                if key in verdict:
                    verdict.setdefault("notes", "")
                    verdict["notes"] = (
                        f"{verdict['notes']}; {key}={verdict[key]}".strip("; ")
                    )
        if verdict["verdict"] == "fail" and not verdict.get("failing"):
            verdict["failing"] = ["the playtest review rejected the build without naming a line"]
        if verdict["verdict"] == "error":
            verdict["failing"] = [(stderr or stdout or f"{label} failed").strip()[:300]]
        self.note(
            "playtest_review",
            f"{label}: {verdict['verdict']}"
            + (f" ({len(verdict.get('failing') or [])} failing)" if verdict.get("failing") else ""),
            verdict=verdict,
        )
        detail = "; ".join(verdict.get("failing") or [])[:300]
        self.post_discord(
            "playtest",
            f"{label}: **{verdict['verdict']}** for {self.run_id or self.slug or 'pipeline'}"
            + (f" — {detail}" if detail else ""),
        )
        media = media_candidates(out)
        if media:
            self.post_media(
                f"Captures for `{self.run_id or self.slug or 'pipeline'}` — "
                f"{verdict['verdict']}",
                media,
            )
        return verdict

    # ---------------------------------------------------------------- fix cycle
    def fix_brief(self, base: Path, iteration: int, defects: list[str]) -> Path:
        text = base.read_text(encoding="utf-8")
        path = self.work_dir / (self.slug or slugify(base.stem)) / f"fix-{iteration}.md"
        path.parent.mkdir(parents=True, exist_ok=True)
        body = (
            text.rstrip()
            + f"\n\n## Fix cycle {iteration}\n\n"
            + "The previous build failed these checks. Fix exactly these, keep everything else:\n\n"
            + "\n".join(f"- {line}" for line in defects)
            + "\n\nProduce complete replacement files, not diffs. Every code block must start "
            + "with `-- file: src/....luau`.\n"
        )
        path.write_text(body, encoding="utf-8")
        self.note("fix_brief", f"iteration {iteration}: {len(defects)} defect(s)", path=str(path))
        return path

    # ------------------------------------------------------------------- publish
    def publish_failed(self, reason: str) -> None:
        """Stop the run on a failed publish, and say so plainly rather than only in the halt."""
        self.status = "stopped"
        self.reason = reason
        self.publish_outcome = "failed"
        self.note("publish_failed", reason[:400])
        if self.deferred_actions:
            self.progress(f"deferred publish failed: {reason[:120]}")
            self._halt_posted = True  # this message already carries the reason
            self.post_discord(
                "halt", f"Deferred `publish` failed after verification: {reason[:200]}"
            )

    def post_halt(self) -> None:
        """Post the stopping reason once; a more specific halt may have said it already."""
        if self.status != "stopped" or self._halt_posted:
            return
        self._halt_posted = True
        self.post_discord("halt", self.reason or "pipeline stopped")

    def publish_place(self, project: Path) -> None:
        if not self.publish:
            if self.deferred_actions:
                # The plan asked to publish and verification passed; only the flag is missing.
                self.publish_outcome = "skipped"
                self.note(
                    "publish_skipped",
                    "deferred publish not executed: --publish was not passed",
                )
                self.progress("deferred publish skipped: no `--publish`")
                self.post_discord(
                    "info",
                    "Deferred `publish` not executed: the build is verified, but `--publish` "
                    "was not passed, so nothing went live.",
                )
            return
        # Publish exactly the place that just passed verification, rather than whatever
        # `find_place_file` would pick out of the project directory.
        place = self.place_file(project)
        if place is None:
            self.publish_failed("no built place to publish")
            return
        try:
            result = actions.execute(
                "publish",
                place,
                department=self.department,
                note="pipeline publish",
                dry_run=self.dry_run,
                db_path=self.db_path,
                md_path=self.md_path,
                author=self.author,
            )
        except actions.ActionError as exc:
            self.publish_failed(str(exc))
            return
        self.publish_outcome = "published"
        self.publish_version = result.version_number
        self.progress(f"published as version **{result.version_number}**")
        self.note(
            "publish",
            "simulated" if result.simulated else f"published (version {result.version_number})",
            result=result.as_dict(),
        )
        self.post_discord(
            "action",
            "publish simulated (no credentials used)"
            if result.simulated
            else f"published `{self.slug or 'build'}` as version **{result.version_number}**",
        )
        if self.inspect_published and not result.simulated:
            self.inspect_place()

    def inspect_place(self) -> None:
        """Boot the just-published place through Luau Execution, or say why that was skipped.

        Inspection is deliberately after the publish: a missing Luau scope is a missing
        permission, not a reason to withhold a verified build. The stage is recorded, so a
        report never implies a live boot was checked when the API refused it.
        """
        script_path = ROOT / "scripts" / "roblox" / "diagnose.luau"
        try:
            script = script_path.read_text(encoding="utf-8")
        except OSError as exc:
            reason = f"cannot read {script_path.name}: {exc}"
            self.note("inspection_skipped", reason)
            self.progress(f"post-publish inspection skipped: {reason[:120]}")
            return
        try:
            result = luau_cloud.run(
                script,
                version=str(self.publish_version) if self.publish_version else None,
                timeout=180,
            )
        except luau_cloud.LuauError as exc:
            reason = str(exc)
            self.note("inspection_skipped", f"post-publish inspection unavailable: {reason}"[:400])
            self.progress(f"post-publish inspection skipped: {reason[:140]}")
            self.post_discord("info", f"Post-publish inspection unavailable: {reason[:220]}")
            return

        report = luau_cloud.describe(result)
        detail = result.failure_detail or result.state
        self.note(
            "inspection",
            "post-publish boot check: passed"
            if result.ok
            else f"post-publish boot check: FAILED ({detail})"[:400],
            output=report[:4000],
        )
        if result.ok:
            self.progress("post-publish boot check passed")
            self.post_discord("action", "Post-publish boot check passed: the place loaded.")
        else:
            self.progress("post-publish boot check **FAILED**; see the report")
            self.post_discord(
                "info",
                f"**Post-publish boot check FAILED:** "
                f"{(result.failure_detail or result.state)[:220]}",
            )

    # ----------------------------------------------------------------------- run
    def run(self, source: Path) -> dict[str, Any]:
        title = None
        initiative = self.intake(source)
        if not self.slug:
            parsed = overnight.load_initiative(initiative)
            title = title_from_slug(Path(parsed.path).stem)
            self.slug = slugify(Path(parsed.path).stem)
        if not self.title:
            self.title = title or title_from_slug(self.slug or "pipeline")

        evidence = self.research(initiative)
        plan_source = evidence
        project = self.project_dir(title)

        iteration = 1
        while iteration <= self.iterations and self.status == "running":
            result = self.build_queue(plan_source, iteration)
            if result["status"] == "halted":
                # The queue stopped (cap, escalation, action failure): the build is partial.
                self.status = "stopped"
                self.reason = (
                    f"run {result['run_id']} halted; see {Path(result['digest']).name}"
                )
                break
            self.record_deferred(result)
            self.progress(
                f"queued **{len(result.get('tasks') or [])}** task(s) — iteration {iteration}"
            )
            written = self.materialize(result, project, title)
            self.progress(
                f"**{len(written)}** Luau file(s) written into `{project.name}`; building and "
                "checking"
            )
            verification = self.verify(project)
            if verification is None:
                break
            defects = [f"{item.tool}: {item.detail(200)}" for item in verification.failures()]
            if defects:
                self.progress(
                    f"{len(defects)} check defect(s) in iteration {iteration}; starting the "
                    "fix cycle"
                )
                plan_source = self.fix_brief(evidence, iteration, defects)
                iteration += 1
                continue
            self.progress(f"build, strict Luau and specs passed (iteration {iteration})")
            if not self.playtest:
                shot = self.capture_build(project)
                if shot is not None:
                    self.progress("build screenshot attached")
                    self.post_media(f"Build preview — `{self.slug}`", [shot])

            verdict = self.run_playtest(project)
            if verdict is None:
                break  # nothing played it; gameplay stays unverified and the report says so
            if verdict["verdict"] == "pass":
                break
            if verdict["verdict"] != "fail":
                self.status = "stopped"
                self.reason = f"playtest {verdict['verdict']}: {verdict.get('notes', '')}"
                break
            plan_source = self.fix_brief(evidence, iteration, verdict.get("failing") or [])
            iteration += 1

        if self.status == "running" and iteration > self.iterations:
            self.status = "stopped"
            self.reason = f"no clean build after {self.iterations} iteration(s)"
        if self.status == "running":
            self.publish_place(project)
        if self.status == "running":
            self.status = "complete"
        self.post_halt()
        self.progress(
            f"finished: **{self.status}**" + (f" — {self.reason}" if self.reason else "")
        )
        summary = self.report(project)
        self.announce_report(summary)
        return summary

    # -------------------------------------------------------------------- report
    def report(self, project: Path) -> dict[str, Any]:
        self.digests.mkdir(parents=True, exist_ok=True)
        stamp = time.strftime("%Y%m%dT%H%M%SZ", time.gmtime())
        path = self.digests / f"pipeline-{stamp}-{self.slug or 'run'}.md"
        place = self.place_file(project)
        played = any(stage["stage"] == "playtest_review" for stage in self.stages)
        lines = [
            f"# Pipeline report — {self.slug or 'run'}",
            "",
            f"- Department: `{self.department}`",
            f"- Mode: {'dry run' if self.dry_run else 'live'} · Shield `{self.mode or 'config default'}`",
            f"- Status: **{self.status}**" + (f" — {self.reason}" if self.reason else ""),
            *([f"- Thread topic: {self.topic}"] if self.topic else []),
            f"- Project: `{project}`",
            f"- Place file: `{place.name if place else 'none'}`",
            "",
            "## Stages",
            "",
            "| Stage | Outcome |",
            "| --- | --- |",
        ]
        lines += [f"| {s['stage']} | {s['summary'].replace('|', '/')} |" for s in self.stages]
        if self.deferred_actions:
            names = ", ".join(f"`{name}`" for name in self.deferred_actions)
            lines += ["", "## Publishing", ""]
            lines.append(
                f"- The plan deferred {names} until after verification, because the pipeline "
                "publishes only once the build checks pass."
            )
            if self.publish_outcome == "published":
                lines.append(
                    f"- Published after verification as version **{self.publish_version}**."
                )
            elif self.publish_outcome == "failed":
                lines.append(f"- Publishing after verification failed: {self.reason}")
            else:
                lines.append(
                    "- It did not publish: `--publish` was not passed, so the verified build "
                    "is built and checked but not live."
                )
        lines += [
            "",
            "## What is proven",
            "",
            "- The Rojo project builds, and pure Luau type-checks and passes its specs."
            if place else "- Nothing was built.",
        ]
        if self.publish_outcome == "published":
            lines.append(
                f"- Published to the live place as version **{self.publish_version}**."
            )
        if self.dry_run:
            lines.append(
                "- Dry run: the place is the Roblox template; no model wrote game code."
            )
        if played:
            lines.append(
                "- A playtest ran and the review returned a verdict; captures and the prompt are "
                "in the project's `captures/` directory."
            )
        else:
            lines += [
                "",
                "## What is NOT proven",
                "",
                "- **The game was never played.** No Studio, no capture, no visual verdict on this"
                " host. Run `scripts/playtest/run_playtest.ps1` on the Windows machine, then feed"
                " its manifest to `scripts/playtest/review_captures.py`.",
                "- Fun, retention and feel cannot be checked by a compiler.",
            ]
        path.write_text("\n".join(lines) + "\n", encoding="utf-8")
        journal.log_event(
            "pipeline_report",
            f"{self.slug}: {self.status} -> {path.name}",
            actor=self.author,
            department=self.department,
            payload={"status": self.status, "reason": self.reason, "project": str(project)},
            db_path=self.db_path,
            md_path=self.md_path,
        )
        return {
            "status": self.status,
            "reason": self.reason,
            "project": str(project),
            "place": str(place) if place else None,
            "report": str(path),
            "stages": self.stages,
        }


# --------------------------------------------------------------------------- CLI
def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="pipeline", description="Document -> researched -> built -> tested Roblox place"
    )
    sub = parser.add_subparsers(dest="command", required=True)

    run = sub.add_parser("run", help="run every stage for one document or initiative")
    run.add_argument("source", help="proposal (.pdf/.docx/.txt/.md) or an initiative file")
    run.add_argument("--db", help="override ledger database path")
    run.add_argument("--md", help="override Markdown mirror path")
    run.add_argument("--halt-dir", help="override halt-marker directory")
    run.add_argument("--rules", help="override shield rules path")
    run.add_argument("--department", default="roblox")
    run.add_argument("--slug")
    run.add_argument("--project", help="project directory (default projects/<slug>)")
    run.add_argument("--work-dir", default=str(WORK_DIR))
    run.add_argument("--digests", default=str(DIGEST_DIR))
    run.add_argument("--dry-run", action="store_true", help="no model calls, no network writes")
    run.add_argument("--skip-research", action="store_true")
    run.add_argument("--trends-limit", type=int, default=30)
    run.add_argument("--max-tasks", type=int, default=8)
    run.add_argument("--iterations", type=int, default=2)
    run.add_argument("--playtest", action="store_true", help="play and review the build")
    run.add_argument(
        "--playtest-backend",
        dest="playtest_mode",
        choices=("auto", "capture", "mcp", "harness"),
        default="auto",
        help=(
            "capture = direct Studio MCP Play-mode PNGs (default on Windows); "
            "mcp = prompt wrapper via LEAD_MCP_PLAYTEST_CMD; harness = record + frame review"
        ),
    )
    run.add_argument("--playtest-cmd", help="recorder command template with {place} and {out}")
    run.add_argument("--playtest-minutes", type=int, default=3)
    run.add_argument("--publish", action="store_true", help="publish the place after a clean build")
    run.add_argument(
        "--inspect",
        dest="inspect_published",
        action=argparse.BooleanOptionalAction,
        default=True,
        help="after a live publish, boot the place through Open Cloud Luau Execution (default on; --no-inspect opts out)",
    )
    run.add_argument("--mode", choices=("autopilot", "strict"))
    run.add_argument("--notify", action="store_true", help="relay the run digest to Discord")
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    source = Path(args.source).expanduser()
    if not source.is_file():
        print(f"error: no such file: {source}", file=sys.stderr)
        return EXIT_CONFIG

    pipeline = Pipeline(
        department=args.department,
        slug=args.slug,
        dry_run=args.dry_run,
        project=Path(args.project) if args.project else None,
        work_dir=Path(args.work_dir),
        digests=Path(args.digests),
        trends_limit=args.trends_limit,
        max_tasks=args.max_tasks,
        iterations=args.iterations,
        publish=args.publish,
        inspect_published=args.inspect_published,
        playtest=args.playtest,
        skip_research=args.skip_research,
        playtest_mode=args.playtest_mode,
        playtest_cmd=args.playtest_cmd,
        playtest_minutes=args.playtest_minutes,
        mode=args.mode,
        notify=args.notify,
        db_path=args.db,
        md_path=args.md,
        halt_dir=args.halt_dir,
        rules_path=args.rules,
    )

    try:
        summary = pipeline.run(source)
    except (PipelineError, overnight.PlanError, roblox.ToolMissing, roblox.ArtifactError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return EXIT_STOPPED
    except overnight.backends.BackendError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return EXIT_CONFIG

    print(json.dumps(
        {key: summary[key] for key in ("status", "reason", "project", "place", "report")}, indent=2
    ))
    return EXIT_OK if summary["status"] == "complete" else EXIT_STOPPED


if __name__ == "__main__":
    env.load()
    raise SystemExit(main())
