import base64
import json
import lzma
import subprocess
import sys
from pathlib import Path

GH = Path(__file__).resolve().parent
parts = sorted(GH.glob("r12_payload_*.b64"))
raw = "".join(p.read_text(encoding="utf-8").strip() for p in parts)
data = json.loads(lzma.decompress(base64.b64decode(raw)).decode("utf-8"))
for name, content in data.items():
    (GH / name).write_text(content, encoding="utf-8", newline="")
raise SystemExit(subprocess.run([sys.executable, str(GH / "r12close.py")]).returncode)
