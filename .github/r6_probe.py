import re, subprocess, pathlib
root = pathlib.Path('.')
out = []
doc = (root / 'docs/MAP-AUDIT-R6-CLOSE.md').read_text(encoding='utf-8')
out.append('=== DOC size %d ===' % len(doc))
out.append('--- HEAD 2500 ---')
out.append(doc[:2500])
out.append('--- HEADINGS ---')
for m in re.finditer(r'(?m)^#{1,3} .*$', doc):
    out.append('%d: %s' % (m.start(), m.group(0)))
out.append('--- SECTION 6 ---')
m6 = doc.find('\n## 6.')
if m6 < 0:
    m6 = doc.find('\n## 6 ')
if m6 >= 0:
    mnext = doc.find('\n## ', m6 + 5)
    out.append(doc[m6:(mnext if mnext > 0 else m6 + 6000)][:6000])
else:
    out.append('section 6 not found')
out.append('--- ROW 6 LINES ---')
for line in doc.splitlines():
    if re.match(r'^\|\s*6\s*\|', line) or 'round-06' in line or 'round 6' in line.lower():
        out.append(line[:800])
out.append('--- TAIL 3500 ---')
out.append(doc[-3500:])
out.append('=== PROGRESS ===')
try:
    out.append((root / 'projects/hidden-gems/progress.json').read_text(encoding='utf-8')[:20000])
except Exception as e:
    out.append(str(e))
out.append('=== BOARD-BOOFY HEAD ===')
out.append((root / 'BOARD-BOOFY.md').read_text(encoding='utf-8')[:1500])
out.append('=== BOARD-BUFFY HEAD ===')
out.append((root / 'BOARD-BUFFY.md').read_text(encoding='utf-8')[:1500])
out.append('=== SAVE-LOCK HEAD ===')
out.append((root / 'SAVE-LOCK.md').read_text(encoding='utf-8')[:1500])
out.append('=== GATES ===')
for cmd in [['python3', 'scripts/maintain.py', '--check', '--tests', '1774'], ['python3', 'scripts/day_page.py', '--check'], ['python3', 'scripts/queue_check.py'], ['python3', 'tools/truth_check.py']]:
    try:
        p = subprocess.run(cmd, capture_output=True, text=True, timeout=300)
        out.append('CMD: ' + ' '.join(cmd))
        out.append('EXIT: %d' % p.returncode)
        out.append('STDOUT:\n' + p.stdout[-3000:])
        out.append('STDERR:\n' + p.stderr[-2000:])
    except Exception as e:
        out.append('CMD: ' + ' '.join(cmd) + ' EXC: ' + repr(e))
(root / 'r6-probe-out.txt').write_text('\n'.join(out), encoding='utf-8')
print('probe written', len(out))
