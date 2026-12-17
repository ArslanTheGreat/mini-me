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
old_loop = '''for _ in range(5):
    r = subprocess.run(["git", "push", "origin", "HEAD:main"], cwd=ROOT)
    if r.returncode == 0:
        break
    subprocess.run(["git", "fetch", "origin", "main"], cwd=ROOT, check=True)
    subprocess.run(["git", "rebase", "origin/main"], cwd=ROOT, check=True)'''
new_loop = '''import time
for _ in range(30):
    r = subprocess.run(["git", "push", "origin", "HEAD:main"], cwd=ROOT)
    if r.returncode == 0:
        break
    time.sleep(1.5)
    subprocess.run(["git", "fetch", "origin", "main"], cwd=ROOT, check=True)
    rb = subprocess.run(["git", "rebase", "origin/main"], cwd=ROOT)
    if rb.returncode != 0:
        subprocess.run(["git", "rebase", "--abort"], cwd=ROOT)
        subprocess.run(["git", "fetch", "origin", "main"], cwd=ROOT, check=True)
        subprocess.run(["git", "rebase", "origin/main"], cwd=ROOT, check=True)'''
data["r12close.py"] = data["r12close.py"].replace(old_loop, new_loop, 1)
data["r12close.py"] = data["r12close.py"].replace('"git", "rm", "-q", h', '"git", "rm", "-q", "-f", h')
for name, content in data.items():
    (GH / name).write_text(content, encoding="utf-8", newline="")
subprocess.run(["git", "add", "-A", ".github"], check=True)
raise SystemExit(subprocess.run([sys.executable, str(GH / "r12close.py")]).returncode)
