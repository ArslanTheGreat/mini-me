import sys, os, time
sys.path.insert(0, '/tmp')
from p44 import *

BASE = ROOT + '/src'

def target(name):
    if os.path.exists(BASE + '/server/' + name + '.luau'):
        return ['ServerScriptService', 'BetaServer', name], 'ModuleScript'
    if os.path.exists(BASE + '/client/' + name + '.luau'):
        return ['StarterPlayer', 'StarterPlayerScripts', 'BetaClient', name], 'ModuleScript'
    return ['ReplicatedStorage', 'Shared', name], 'ModuleScript'

def push(names):
    for name in names:
        parts, cls = target(name)
        path = BASE + ('/server/' if parts[1] == 'BetaServer' else '/client/' if parts[2] == 'BetaClient' else '/shared/') + name + '.luau'
        for attempt in range(3):
            try:
                r = set_source(parts, cls, path)
                print(name, r[-30:], flush=True)
                break
            except Exception as e:
                print('retry', name, str(e)[:60], flush=True)
                try:
                    call('start_stop_play', is_start=False, studio_id=SID)
                except Exception:
                    pass
                time.sleep(4)
        else:
            print('FAIL', name, flush=True)

if __name__ == '__main__':
    names = sys.argv[1:]
    push(names)
