import base64, json, pathlib, subprocess, sys, time, zlib
import zstandard as zstd

root = pathlib.Path('projects/hidden-gems-beta/src')
mapping = (('shared', 'ReplicatedStorage.Shared'), ('server', 'ServerScriptService.BetaServer'), ('client', 'StarterPlayer.StarterPlayerScripts.BetaClient'))
all_src = {}
for folder, prefix in mapping:
    base = root / folder
    for p in sorted(base.rglob('*.luau')):
        rel = p.relative_to(base).with_suffix('')
        all_src[prefix + '.' + '.'.join(rel.parts)] = p.read_text(encoding='utf-8')

hb = 'StarterPlayer.StarterPlayerScripts.BetaClient.HudButtons'
lines = all_src[hb].splitlines(keepends=True)
patched = 0
for idx in (176, 414, 597):
    if 'TextSize = 11' not in lines[idx]:
        raise SystemExit(f'HudButtons line {idx+1} unexpected: {lines[idx]!r}')
    lines[idx] = lines[idx].replace('TextSize = 11', 'TextSize = 12')
    patched += 1
if patched != 3:
    raise SystemExit('HudButtons patch count mismatch')
all_src[hb] = ''.join(lines)
(root / 'client' / 'HudButtons.luau').write_text(all_src[hb], encoding='utf-8')
print('patched HudButtons lines 177,415,598')

def git(*args):
    return subprocess.run(['git', *args], text=True, capture_output=True)

git('config', 'user.name', 'Buffy')
git('config', 'user.email', 'buff@freebuff.local')
git('add', str(root / 'client' / 'HudButtons.luau'))
if not git('diff', '--cached', '--quiet').returncode == 0:
    r = git('commit', '-m', 'HUD: HudButtons text sizes 11 px -> 12 px at lines 177, 415, 598')
    print('commit:', r.returncode, r.stdout.strip(), r.stderr.strip())
    pushed = False
    for attempt in range(5):
        r = git('push', 'origin', 'HEAD:main')
        print('push:', r.returncode, r.stderr.strip()[-300:])
        if r.returncode == 0:
            pushed = True
            break
        git('fetch', 'origin', 'main')
        rb = git('rebase', 'origin/main')
        print('rebase:', rb.returncode, rb.stderr.strip()[-300:])
        time.sleep(2)
    if not pushed:
        raise SystemExit('could not push HudButtons patch to main')

base_sha = 'abc0bed77c0eec47d749f92e073e701dc2a3f86a'
out = subprocess.check_output(['git', 'diff', '--name-only', 'fb0b18f10871be7125827c2dcb06958a21536d84', 'HEAD', '--', 'projects/hidden-gems-beta/src'], text=True)
changed = set()
for line in out.splitlines():
    p = pathlib.Path(line)
    if p.suffix != '.luau':
        continue
    rel = p.relative_to(root)
    folder = rel.parts[0]
    prefix = dict(mapping).get(folder)
    if prefix:
        changed.add(prefix + '.' + '.'.join(rel.relative_to(folder).with_suffix('').parts))
changed.update([
    'StarterPlayer.StarterPlayerScripts.BetaClient.HudButtons',
    'StarterPlayer.StarterPlayerScripts.BetaClient.GearPanel',
    'StarterPlayer.StarterPlayerScripts.BetaClient.GirlCardsClient',
    'ServerScriptService.BetaServer.CreatureLife',
    'ServerScriptService.BetaServer.CreatureShells',
    'ServerScriptService.BetaServer.BlockyBody',
])
changed = sorted(changed)
missing = [x for x in changed if x not in all_src]
if missing:
    raise SystemExit('missing changed paths: ' + repr(missing))

manifest = {p: [len(t.encode('utf-8')), zlib.crc32(t.encode('utf-8')) & 0xffffffff] for p, t in all_src.items()}
head = subprocess.check_output(['git', 'rev-parse', 'HEAD'], text=True).strip()
bundle = {'version': 1, 'head': head, 'base': base_sha, 'manifest': manifest, 'files': {p: all_src[p] for p in changed}}
raw = json.dumps(bundle, separators=(',', ':')).encode('utf-8')
comp = zstd.ZstdCompressor(level=19).compress(raw)
b64 = base64.b64encode(comp).decode('ascii')
outdir = pathlib.Path('bundle')
outdir.mkdir(exist_ok=True)
for old in outdir.glob('chunk-*.txt'):
    old.unlink()
chunks = []
for i in range(0, len(b64), 11400):
    c = b64[i:i+11400]
    name = f'chunk-{len(chunks):02d}.txt'
    (outdir / name).write_text('\n'.join(c[j:j+76] for j in range(0, len(c), 76)) + '\n', encoding='utf-8')
    chunks.append(name)
meta = {'head': head, 'chunks': len(chunks), 'compressed_bytes': len(comp), 'raw_bytes': len(raw), 'files': len(changed), 'manifest_entries': len(manifest), 'chunk_names': chunks, 'paths': changed}
(outdir / 'meta.json').write_text(json.dumps(meta, indent=1), encoding='utf-8')
print(meta)
