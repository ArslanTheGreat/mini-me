"""Shared reads for Card Audit Pass 79: card lane text collection, fault audit and 320 px fit."""
from __future__ import annotations

import importlib.util
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass45_pin import ROOT, ROSTER, ART, MAP_ART, CLIENT, MAP_CLIENT, text_width, wrap_lines  # noqa: F401
from card_pass67_pin import SERVER, MAP_SERVER, COMP, MAP_COMP, TRUTH, MAP_TRUTH, GROUND_SERVER, MAP_GROUND_SERVER  # noqa: F401
from card_pass76_pin import roster_look_rows, expected_look  # noqa: F401

AUDIT = ROOT / "scripts" / "test" / "card_text_audit.py"
REPORT = ROOT / "docs" / "CARD-AUDIT-PASS79.md"
TEXT_DOC = ROOT / "docs" / "CARD-TEXT-AUDIT.md"
LEDGER = ROOT / "docs" / "PROOF-LEDGER.md"
BETA_ROOT = ROOT / "projects" / "hidden-gems-beta" / "src"
MAP_ROOT = ROOT / "projects" / "hidden-gems"
ASSETS = ROOT / "projects" / "hidden-gems-beta" / "assets" / "card-art"
MAP_ASSETS = ROOT / "projects" / "hidden-gems" / "assets" / "card-art"


def read(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def load_audit(case):
    case.assertTrue(AUDIT.is_file(), "scripts/test/card_text_audit.py must exist")
    spec = importlib.util.spec_from_file_location("card_text_audit_pass79", AUDIT)
    case.assertIsNotNone(spec, "audit module spec")
    module = importlib.util.module_from_spec(spec)
    sys.modules["card_text_audit_pass79"] = module
    spec.loader.exec_module(module)
    return module


def audit_result(case):
    module = load_audit(case)
    result = module.audit()
    case.assertIsInstance(result, dict)
    return result


def json_run(case) -> dict:
    import subprocess
    case.assertTrue(AUDIT.is_file(), "scripts/test/card_text_audit.py must exist")
    proc = subprocess.run([sys.executable, str(AUDIT), "--json"], cwd=str(ROOT),
                          capture_output=True, text=True)
    case.assertEqual(proc.returncode, 0, proc.stdout + proc.stderr)
    return json.loads(proc.stdout)
