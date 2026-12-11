#!/usr/bin/env bash
# Start both paper loops under the supervisor, in one command.
#
#   ./start.sh            run in the foreground; Ctrl-C stops both loops
#   ./start.sh --detach   run in the background; output goes to state/supervisor.out
#
# A second copy refuses to start: the lock on state/start.lock is held for as long as the
# supervisor runs, and each loop also holds its own lock.
set -euo pipefail
cd "$(dirname "$0")"

mkdir -p state
rm -f state/STOP

# fd 9 stays open across `exec` and is inherited by the supervisor and its children.
exec 9>state/start.lock
if ! flock -n 9; then
  echo "paper loops are already running: state/start.lock is held" >&2
  exit 1
fi

export PYTHONUNBUFFERED=1
if [[ "${1:-}" == "--detach" ]]; then
  nohup python3 supervisor.py >> state/supervisor.out 2>&1 &
  echo "paper loops started in the background, supervisor pid $!"
  echo "log: $(pwd)/state/supervisor.out"
  exit 0
fi

echo "paper loops starting; log: $(pwd)/state/supervisor.log"
exec python3 supervisor.py
