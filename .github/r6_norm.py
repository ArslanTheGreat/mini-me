import pathlib, subprocess, sys
ROOT = pathlib.Path('.')
cli = ROOT / '.github/r6_close.py'
s = cli.read_text(encoding='utf-8')
a = s.index('    exp = [')
b = s.index("    b64 = b''.join")
new = ("    src_dir = ROOT / '.r6src'\n"
       "    files = sorted(src_dir.glob('*.b64')) if src_dir.exists() else []\n"
       "    if len(files) != 1:\n"
       "        fail('chunk count', repr([p.name for p in files]))\n"
       "    raw = files[0].read_bytes()\n"
       "    clean = b''.join(raw.split())\n"
       "    files[0].write_bytes(clean)\n")
s = s[:a] + new + s[b:]
old = "'.github/r6_close.py', '.github/workflows/r6-close.yml'"
if old in s:
    s = s.replace(old, "'.github/r6_close.py', '.github/workflows/r6-close.yml', '.github/r6_norm.py', '.github/workflows/r6-norm.yml'")
cli.write_text(s, encoding='utf-8')
p = subprocess.run([sys.executable, '.github/r6_close.py'])
sys.exit(p.returncode)
