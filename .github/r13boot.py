import base64
import json
import lzma
import subprocess
import sys
from pathlib import Path

GH = Path(__file__).resolve().parent
parts = sorted(GH.glob("r13_payload_*.b64"))
raw = "".join(p.read_text(encoding="utf-8").strip() for p in parts)
data = json.loads(lzma.decompress(base64.b64decode(raw)).decode("utf-8"))
for rel, content in data["files"].items():
    target = GH.parent / rel
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(content, encoding="utf-8", newline="")
(GH / "r13close.py").write_text(data["close"], encoding="utf-8", newline="")
(GH / "r13_meta.json").write_text(json.dumps(data["meta"]), encoding="utf-8", newline="")
raise SystemExit(subprocess.run([sys.executable, str(GH / "r13close.py")]).returncode)
