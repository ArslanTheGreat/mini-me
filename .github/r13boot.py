import base64
import json
import lzma
import subprocess
import sys
from pathlib import Path

GH = Path(__file__).resolve().parent
ROOT = GH.parent
parts = sorted(GH.glob("r13_payload_*.b64"))
raw = "".join(p.read_text(encoding="utf-8").strip() for p in parts)
data = json.loads(lzma.decompress(base64.b64decode(raw)).decode("utf-8"))
close = data["close"]
old = 'for helper in [".github/r13boot.py", ".github/workflows/tmp-r13close.yml", *[p.name for p in Path(".github").glob("r13_payload_*.b64")]]:\n    run("git", "rm", "-f", "-q", f".github/{helper}")'
new = 'for helper in [".github/r13boot.py", ".github/workflows/tmp-r13close.yml"] + [f".github/{p.name}" for p in Path(".github").glob("r13_payload_*.b64")]:\n    run("git", "rm", "-f", "-q", helper)'
if old not in close:
    raise SystemExit("close helper block not found")
data["close"] = close.replace(old, new, 1)
for rel, content in data["files"].items():
    target = ROOT / rel
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(content, encoding="utf-8", newline="")
(GH / "r13close.py").write_text(data["close"], encoding="utf-8", newline="")
(GH / "r13_meta.json").write_text(json.dumps(data["meta"]), encoding="utf-8", newline="")
raise SystemExit(subprocess.run([sys.executable, str(GH / "r13close.py")]).returncode)
