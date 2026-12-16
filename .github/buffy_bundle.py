import base64, json, pathlib, subprocess, zlib
import zstandard as zstd

root = pathlib.Path('projects/hidden-gems-beta/src')
mapping = (('shared', 'ReplicatedStorage.Shared'), ('server', 'ServerScriptService.BetaServer'), ('client', 'StarterPlayer.StarterPlayerScripts.BetaClient'))
all_src = {}
for folder, prefix in mapping:
    base = root / folder
    for p in sorted(base.rglob('*.luau')):
        rel = p.relative_to(base).with_suffix('')
        all_src[prefix + '.' + '.'.join(rel.parts)] = p.read_text(encoding='utf-8')

base_sha = 'abc0bed77c0eec47d749f92e073e701dc2a3f86a'
out = subprocess.check_output(['git', 'diff', '--name-only', base_sha, 'HEAD', '--', 'projects/hidden-gems-beta/src'], text=True)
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
    'ReplicatedStorage.Shared.Config',
    'ReplicatedStorage.Shared.Landing',
    'ReplicatedStorage.Shared.PickaxeLadder',
    'ReplicatedStorage.Shared.PickaxeTiers',
    'ServerScriptService.BetaServer.CuttingHouse',
    'ServerScriptService.BetaServer.DayCycle',
    'ServerScriptService.BetaServer.DeepWell',
    'ServerScriptService.BetaServer.FallSave',
    'ServerScriptService.BetaServer.FindGround',
    'ServerScriptService.BetaServer.GirlCards',
    'ServerScriptService.BetaServer.GreatTreeRoute',
    'ServerScriptService.BetaServer.Guidance',
    'ServerScriptService.BetaServer.Hoverboard',
    'ServerScriptService.BetaServer.MineLife',
    'ServerScriptService.BetaServer.MiningService',
    'ServerScriptService.BetaServer.PhysicalMining',
    'ServerScriptService.BetaServer.RusticShapes',
    'ServerScriptService.BetaServer.SeamRush',
    'ServerScriptService.BetaServer.ServerGuard',
    'ServerScriptService.BetaServer.Shop',
    'ServerScriptService.BetaServer.TravelDoors',
    'ServerScriptService.BetaServer.VillageCavern',
    'StarterPlayer.StarterPlayerScripts.BetaClient.HudButtons',
    'StarterPlayer.StarterPlayerScripts.BetaClient.TravelDoorsClient',
    'StarterPlayer.StarterPlayerScripts.BetaClient.TreeDepthClient',
    'StarterPlayer.StarterPlayerScripts.BetaClient.VillageReveal',
    'StarterPlayer.StarterPlayerScripts.BetaClient.WorldMotion',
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
