# BRIDGE-AFTER-PLAY - why the bridge dies after a Play

Spec only. No game code. Read `docs/BRIDGE-TROUBLE.md` first.

## 1. What we know

- Exact symptom: after a Play stops and Studio returns to Edit, `get_studio_state` stops answering. `/health` still returns 200, but the call times out and only a full Studio restart brings it back.
- Logs show nothing after the bridge starts: there is no per-call log and no DataModel-change log. The first sign is the caller's `timed out` or `tool failed`.
- What the bridge does on Play -> Edit: one `StdioMCPClient` child is kept for the whole session (`studio_mcp_capture.py:57-70`), and `get_studio_state` is read once at startup in `Bridge.describe` (`mcp_http_bridge.py:264-293`). It does not re-list or re-target when the DataModel changes. `call` retries the same `studio_id` for up to 60 s (`mcp_http_bridge.py:529-563`), then gives up.

## 2. Likely causes, cheapest first

- **Plugin server stops listening on the studio change:** `list_roblox_studios` and `get_studio_state` both time out while `/health` is 200; toggling MCP or restarting Studio fixes it.
- **Socket bound to the old session:** `sessions` still lists the old studio id and port, but `get_studio_state` fails; a fresh `sessions` after plugin reload shows a new id or none.
- **Timeout too short:** the call says `timed out` at 20 s while a 60 s call or a direct `studio_hub.py call` returns; check `--timeout` and the bridge serve timeout.
- **Plugin GUI closed:** `tools/list` returns no tools or `get_studio_state` is absent; check Assistant > MCP Servers > Enable Studio as MCP server and the plugin window.
- **Two Studio windows confuse the id:** `sessions` shows two ids and the call lands on the wrong one; check `studio_id` in each row and pass a target.

## 3. Three fixes to try, in order

1. **Reload the plugin only.** In Studio, turn Assistant > MCP Servers > Enable Studio as MCP server off, then on. Do not close Studio. Check: `py -3 scripts\playtest\studio_hub.py sessions` shows one row, and `get_studio_state` answers. This is the safest fix for Master's open place.
2. **Re-list sessions and re-target.** Run `py -3 scripts\playtest\studio_hub.py sessions`, take the current `studio_id`, and pass `--target <studio-id>` (or set `ROBLOX_MCP_STUDIO_ID`). Check: `get_studio_state` answers and `list_roblox_studios` shows one window.
3. **Keep-alive before each write.** Before any write, call `get_studio_state` or `list_roblox_studios`; if it fails, stop and report. Check: a dead session is caught before `save` or `luau --dm Edit`; a failed write must not print a save line.

## 4. What never to do

- Never restart Studio without telling Master.
- Never let a failed write look like a successful save; print the error and stop.
- Never retry a save twice; one save attempt, then report.

## 5. Report line when the bridge stops answering

Print this line the moment a call fails, before any retry:

```text
[bridge] DOWN at <HH:MM:SS> studio=<studio_id> last_ok=<tool>@<HH:MM:SS> error=<exact error line> next=<one step>
```

Example: `[bridge] DOWN at 09:03:12 studio=ad08a4a4-b86f-4ad8-9203-de108bdc0a36 last_ok=get_studio_state@09:02:41 error=timed out next=reload plugin only`.
