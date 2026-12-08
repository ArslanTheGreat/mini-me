"""Tests for the checked-in Build Brain ledger and scoring tool."""

from __future__ import annotations

import importlib.util
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
BRAIN_SCRIPT = ROOT / "scripts" / "brain.py"
SPEC = importlib.util.spec_from_file_location("hidden_gems_brain", BRAIN_SCRIPT)
if SPEC is None or SPEC.loader is None:  # pragma: no cover - import setup failure
    raise RuntimeError("could not import scripts/brain.py")
brain = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(brain)


class BrainTest(unittest.TestCase):
    def setUp(self) -> None:
        self.temp = tempfile.TemporaryDirectory()
        self.directory = Path(self.temp.name)

    def tearDown(self) -> None:
        self.temp.cleanup()

    def seed(self, entries=None, candidates=None) -> None:
        (self.directory / "ledger.json").write_text(
            json.dumps({"schema": 1, "entries": entries or []}), encoding="utf-8"
        )
        (self.directory / "candidates.json").write_text(
            json.dumps({"schema": 1, "candidates": candidates or []}), encoding="utf-8"
        )

    def test_record_is_append_only_and_revisioned(self) -> None:
        first = brain.add_entry(
            self.directory,
            kind="research",
            title="A finding",
            summary="First reading",
            source="https://kenney.nl/assets/ui-pack",
            tags="bond,retention",
            confidence=0.7,
        )
        second = brain.add_entry(
            self.directory,
            kind="research",
            title="A finding",
            summary="Second reading",
            source="https://kenney.nl/assets/ui-pack",
            tags="bond,retention,new",
            confidence=0.8,
        )
        self.assertEqual(first, second)
        data = json.loads((self.directory / "ledger.json").read_text(encoding="utf-8"))
        self.assertEqual(len(data["entries"]), 1)
        entry = data["entries"][0]
        self.assertEqual(entry["revision"], 2)
        self.assertEqual(entry["summary"], "Second reading")
        self.assertEqual(entry["tags"], ["bond", "retention", "new"])
        self.assertEqual(len(entry["history"]), 1)
        self.assertEqual(entry["history"][0]["summary"], "First reading")

    def test_research_requires_a_real_url(self) -> None:
        with self.assertRaises(ValueError):
            brain.add_entry(
                self.directory,
                kind="research",
                title="No source",
                summary="This must not be accepted.",
            )

    def test_placeholder_and_local_sources_are_rejected(self) -> None:
        for url in (
            "https://example.com/audit-probe",
            "https://localhost/evidence",
            "https://127.0.0.1/evidence",
            "https://research.invalid/evidence",
            "https://not-a-domain",
        ):
            self.assertFalse(brain.validate_url(url), url)
        self.assertTrue(brain.validate_url("https://kenney.nl/assets/ui-pack"))

    def test_check_passes_on_a_seeded_brain_and_rejects_dangling_evidence(self) -> None:
        self.seed(
            entries=[
                {
                    "id": "r1",
                    "kind": "research",
                    "title": "Evidence",
                    "summary": "A useful finding.",
                    "source": "https://kenney.nl/assets/ui-pack",
                    "tags": ["test"],
                    "confidence": 0.8,
                    "status": "active",
                }
            ],
            candidates=[
                {
                    "id": "c1",
                    "title": "Candidate",
                    "status": "proposed",
                    "impact": 4,
                    "effort": 2,
                    "risk": 1,
                    "novelty": 0.6,
                    "confidence": 0.7,
                    "evidence": ["r1"],
                }
            ],
        )
        self.assertEqual(brain.check(self.directory), [])
        data = json.loads((self.directory / "candidates.json").read_text(encoding="utf-8"))
        data["candidates"][0]["evidence"] = ["missing"]
        (self.directory / "candidates.json").write_text(json.dumps(data), encoding="utf-8")
        errors = brain.check(self.directory)
        self.assertTrue(any("dangling evidence" in error for error in errors), errors)

    def test_candidate_score_is_bounded_and_evidence_weighted(self) -> None:
        entries = [
            {
                "id": "a",
                "kind": "research",
                "title": "A",
                "summary": "A",
                "confidence": 0.9,
                "tags": [],
                "status": "active",
            },
            {
                "id": "b",
                "kind": "research",
                "title": "B",
                "summary": "B",
                "confidence": 0.9,
                "tags": [],
                "status": "active",
            },
        ]
        weak = {
            "id": "weak",
            "title": "Weak",
            "status": "proposed",
            "impact": 5,
            "effort": 1,
            "risk": 1,
            "novelty": 0.2,
            "confidence": 0.5,
            "evidence": [],
        }
        strong = dict(weak, id="strong", evidence=["a", "b"])
        weak_score = brain.score_candidate(weak, entries)
        strong_score = brain.score_candidate(strong, entries)
        self.assertGreater(strong_score, weak_score)
        self.assertGreaterEqual(strong_score, 0)
        self.assertLessEqual(strong_score, 1)

    def test_next_ranks_proposed_only(self) -> None:
        self.seed(
            entries=[],
            candidates=[
                {
                    "id": "open",
                    "title": "Open idea",
                    "status": "proposed",
                    "impact": 5,
                    "effort": 1,
                    "risk": 1,
                    "novelty": 0.9,
                    "confidence": 0.8,
                    "evidence": [],
                },
                {
                    "id": "shipped",
                    "title": "Already done",
                    "status": "shipped",
                    "impact": 5,
                    "effort": 1,
                    "risk": 1,
                    "novelty": 0.9,
                    "confidence": 0.8,
                    "evidence": [],
                },
            ],
        )
        text = brain.next_markdown(self.directory, 3)
        self.assertIn("Open idea", text)
        self.assertNotIn("Already done", text)

    def test_brief_turns_an_idea_into_a_ranked_contract(self) -> None:
        self.seed(
            entries=[
                {
                    "id": "r1",
                    "kind": "research",
                    "title": "Companion bonding",
                    "summary": "Shared activity builds attachment.",
                    "source": "https://kenney.nl/assets/ui-pack",
                    "tags": ["bond", "companion"],
                    "confidence": 0.8,
                    "status": "active",
                }
            ],
            candidates=[
                {
                    "id": "bond-depth",
                    "title": "Deepen the Muse bond",
                    "summary": "A persistent current-line and next-rank surface.",
                    "status": "proposed",
                    "impact": 4,
                    "effort": 2,
                    "risk": 1,
                    "novelty": 0.7,
                    "confidence": 0.8,
                    "evidence": ["r1"],
                    "tags": ["bond", "companion"],
                }
            ],
        )
        text = brain.brief(self.directory, "make the Muse bond deeper", 2)
        self.assertIn("# Build brief — make the Muse bond deeper", text)
        self.assertIn("Deepen the Muse bond", text)
        self.assertIn("## Slice contract", text)
        self.assertIn("kenney.nl", text)
        self.assertIn("brain.py brief", text)

    def test_brief_refuses_an_unmatched_idea_without_force(self) -> None:
        self.seed(
            candidates=[
                {
                    "id": "c1",
                    "title": "Muse bond depth",
                    "summary": "A companion relationship surface.",
                    "status": "proposed",
                    "impact": 4,
                    "effort": 2,
                    "risk": 1,
                    "novelty": 0.7,
                    "confidence": 0.8,
                    "evidence": [],
                }
            ]
        )
        text = brain.brief(self.directory, "add a fishing minigame", 2)
        self.assertIn("No candidate in the brain matches", text)
        self.assertIn("candidates.json", text)
        forced = brain.brief(self.directory, "add a fishing minigame", 2, force=True)
        self.assertIn("Muse bond depth", forced)

    def test_verify_records_the_actual_gate(self) -> None:
        self.seed()
        artifact = self.directory / "artifact.rbxlx"
        artifact.write_text("build", encoding="utf-8")
        entry_id = brain.verify(
            self.directory,
            tests=496,
            selene=0,
            analyze=0,
            build=str(artifact),
        )
        data = json.loads((self.directory / "ledger.json").read_text(encoding="utf-8"))
        entry = next(item for item in data["entries"] if item["id"] == entry_id)
        self.assertEqual(entry["kind"], "metric")
        self.assertIn("tests=496", entry["summary"])
        self.assertIn("selene_errors=0", entry["summary"])
        with self.assertRaises(ValueError):
            brain.verify(
                self.directory,
                tests=496,
                selene=0,
                analyze=0,
                build=str(self.directory / "missing.rbxlx"),
            )

    def test_report_contains_state_and_loop(self) -> None:
        self.seed()
        text = brain.report(self.directory)
        self.assertIn("# Hidden Gems Build Brain", text)
        self.assertIn("## Next experiments", text)
        self.assertIn("scripts/brain.py check", text)
        written = subprocess.run(
            [sys.executable, str(BRAIN_SCRIPT), "--brain", str(self.directory), "report", "--write"],
            cwd=ROOT,
            check=True,
            capture_output=True,
            text=True,
        )
        self.assertIn("Wrote", written.stdout)
        self.assertTrue((self.directory / "STATE.md").exists())

    def test_decide_updates_a_candidate(self) -> None:
        self.seed(
            candidates=[
                {
                    "id": "c1",
                    "title": "Candidate",
                    "status": "proposed",
                    "impact": 4,
                    "effort": 2,
                    "risk": 1,
                    "novelty": 0.6,
                    "confidence": 0.7,
                    "evidence": [],
                }
            ]
        )
        brain.decide(self.directory, "c1", "testing", "Worth one focused pass.")
        data = json.loads((self.directory / "candidates.json").read_text(encoding="utf-8"))
        self.assertEqual(data["candidates"][0]["status"], "testing")
        self.assertEqual(data["candidates"][0]["decision"], "Worth one focused pass.")

    def test_cli_check_reads_the_requested_brain(self) -> None:
        self.seed()
        result = subprocess.run(
            [sys.executable, str(BRAIN_SCRIPT), "--brain", str(self.directory), "check"],
            cwd=ROOT,
            capture_output=True,
            text=True,
        )
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertIn("Brain check passed", result.stdout)

    def test_checked_in_brain_is_valid(self) -> None:
        errors = brain.check(ROOT / "brain")
        self.assertEqual(errors, [])


if __name__ == "__main__":
    unittest.main()
