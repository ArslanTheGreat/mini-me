"""NPC audit pass 52 helpers: boot, leave, wait and server-trust source checks (TEST ONLY)."""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / "projects/hidden-gems-beta/src"
MAP = ROOT / "projects/hidden-gems"


def text(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def flat(value: str) -> str:
    return " ".join(value.split())


def section(code: str, start: str, end: str) -> str:
    a = code.index(start)
    b = code.index(end, a + len(start))
    return code[a:b]
