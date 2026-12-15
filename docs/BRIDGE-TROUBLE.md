# BRIDGE TROUBLE - what failed, the order to check, and the fallback

No game code, no Studio call and no publish. Use this before any restart.

## 1. Failures we have seen
- **Cloudflare quick-tunnel hostname returns `NXDOMAIN` on 2026-12-15:** on two separate tunnel starts, the quick-tunnel hostnames `valley-secondary-budget-routines` and `dozens-surgeons-oliver-offerings` returned `NXDOMAIN` from two independent resolvers, while `cloudflared` reported the tunnel registered and the local bridge answered `/health` 200. Failure mode: the local bridge is fine, but the public name is never published. They came back later on 2026-12-15. The local route is now the watcher `tools/auto_pull.py` (`docs/AUTO-PULL.md`) through the local bridge at `http://127.0.0.1:8787`, so work no longer depends on the tunnel. Fallback if a tunnel is still needed: start another quick tunnel on the same port, or use a named tunnel.
- **Cloudflare `524` on `/rpc` with `/health` returning 200:** the tunnel is fine and Studio is not answering. Master restarts the MCP bridge; we do not retry in a loop.
- **Bridge silent after a Play:** `GET /health` gives 200, then the next call hangs or hits the 20 s timeout. Restart worked: close Studio, stop every `studio_hub.py start` terminal and the hub, start the hub, wait for `/health` 200, reopen Studio, start one bridge per window. **No permanent fix yet.**
- **`EditableImage is not accessible`:** Studio blocks the editable image API. Fix: Game Settings > Security, turn on EditableImage/EditableMesh access, then restart Play.
- **Asset upload refused as unauthorized or not approved:** Open Cloud returns 401/403, or `scripts/roblox_upload_asset.py` says `asset not approved`. Fix: use a key with `asset:write` and the owner's `--creator-user-id`; wait for Roblox approval. No local bypass.
- **`non-hexadecimal number found in fromhex` on a chunked capture:** a chunk is cut or carries a non-hex character. Fix: drop the partial chunk, re-read in smaller whole chunks, and join only complete hex.
- **Save-lock held by the other side:** `scripts/lock_check.py` prints `LOCK HELD` with the other name. Fix: do not save; wait for release or ask. Take over only when it reads `STALE`.
- **Version History window looked like a rollback:** an old window shows old scripts. Fix: close that local copy without saving, reopen the cloud place, and read `docs/VERSION-HISTORY.md`. Never press Restore.

## 2. Decision tree for "the bridge does not answer"
Run in order. Stop at the first failure and do not write.

1. **Studio id:** `py -3 scripts\playtest\studio_hub.py sessions` - read `studio_id` and `place_id`. No row means no bridge.
2. **Cloud place:** the Studio title must say BETA; then `python3 tools/beta_bridge.py luau --dm Edit --code "return game.PlaceId, game.GameId, game.Name"` must print `102583151469622` and `10783977372`. A guard refusal names the ids; stop and report.
3. **`get_studio_state`:** `py -3 scripts\playtest\studio_hub.py call --target <studio-id> --tool get_studio_state --arguments "{}"` must answer with the open place.
4. **Read before write:** `python3 tools/beta_bridge.py console` - if it prints, the bridge answers; only now try a write.
5. **Stop and report:** if any step fails, send the report in section 4 and wait. Do not guess.

## 3. Never do while it is down

- Never restart Studio without telling Master.
- Never click Version History in the live BETA session.
- Never press Save on a window you did not open from the cloud place.
- Never use `--allow-non-beta`.

## 4. What to report to Master and to me

- The studio id, exactly as shown by `sessions`.
- The last thing that worked, with its time or version.
- The exact error line, copied whole; do not shorten it.
- The one step you will try next.

## 5. Fallback with no bridge at all

Code, tests, plans and repo work still move: write or review `src` and `src`-side tools, run `python3 -m unittest discover -s scripts/test`, and write plans or docs. A dead bridge is never a dead night.

## Restart sequence (Windows)

```powershell
py -3 scripts\playtest\studio_hub.py hub
py -3 scripts\playtest\studio_hub.py start
py -3 scripts\playtest\studio_hub.py sessions
```

`GET /health` must show `HTTP/1.0 200 OK`, `Server: StudioHub/1.0`, and `{"ok": true, "hub": true, "count": 0, "sessions": []}`. Bridge health shows `StudioMCPBridge/1.0`. Save a new `ROBLOX_MCP_BRIDGE_URL` in Freebuff when the hub restarts; the token stays the same.
