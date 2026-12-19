#!/usr/bin/env bash
set -e
python3 - <<'PY'
from pathlib import Path
parts = []
for i in range(4):
    t = Path(f'.github/workflows/tmp-v900-{i}').read_text()
    parts.append(t.split('\n', 1)[1])
dup = 'd5+7z93n7nP3ufvcfe4+d5+7z93n7nP3ufvcfe4'
parts[3] = parts[3].replace(dup, 'd5+7z93n7nP3ufvcfe4')
Path('/tmp/v900.b64').write_text(''.join(parts))
PY
mkdir -p /tmp/v900
base64 -d /tmp/v900.b64 > /tmp/v900.tar.gz
tar xzf /tmp/v900.tar.gz -C /tmp/v900
test -s /tmp/v900/.tmp_v900_sync.diff
git config user.name "BUCK (Buffy)"
git config user.email "bucky@users.noreply.github.com"
git apply --index /tmp/v900/.tmp_v900_sync.diff
git commit -m "Sync BETA v900 mining rebalance into repo main"
SYNC=$(git rev-parse HEAD)
git apply --index /tmp/v900/.tmp_v900_board.diff
sed -i "s/__SYNC_COMMIT__/$SYNC/g" BOARD-BOOFY-ADD.md
git add BOARD-BOOFY-ADD.md
git commit -m "Add board entry for BETA v900 repo sync"
git rm -f .github/workflows/tmp-v900-0 .github/workflows/tmp-v900-1 .github/workflows/tmp-v900-2 .github/workflows/tmp-v900-3 .github/workflows/tmp-buffy-v900.yml .github/workflows/tmp-v900-run.sh
git commit -m "Remove temp v900 push files"
git fetch origin main
git rebase origin/main
git push origin HEAD:main
