# One tunnel, several Studio windows

How to give the cloud agent every Studio window you have open: the live BETA place, Hollow
Lanterns W02 (place `88551879661322`), Lost Meridian W03 (place `91217345840369`), and any other
window. One command starts each window. One command starts the tunnel. One word, `--target`,
picks the window.

## How one window reaches the cloud today

Roblox Studio runs its built-in MCP server as a local process on your PC. It talks over standard
input and output, not over a network port, so nothing outside your PC can reach it. The helper
`start_capture.py` makes one of those processes reachable: it starts `mcp_http_bridge.py serve`
on `127.0.0.1:8787`, which keeps the local Studio process and answers `POST /rpc` for it, then it
starts a Cloudflare quick tunnel to that port. The tunnel prints one random public URL. You
paste that URL and the token into Freebuff under Settings → Project settings → Secrets, and from
then on the cloud agent calls `mcp_http_bridge.py capture`, `look`, `clip` or `preview` against
that URL, with `Authorization: Bearer <token>` on every request.

That chain has one seam: one bridge process, one port and one tunnel URL per Studio window. A
second Studio window needs a second bridge on a second port, so it needs a second tunnel and a
second URL, and you would have to paste a new URL each time you add a window. The cloud agent
also has no way to say which window a screenshot should come from.

## What this adds

Three small pieces, all in [`scripts/playtest/studio_hub.py`](../scripts/playtest/studio_hub.py):

- a **registry** file, `captures/studio-sessions.json`, with one row per open window: `port`,
  `place_id`, `universe_id`, `name`, `last_seen`;
- a **launcher**, `studio_hub.py start`, that picks a free port, starts one bridge for one
  window, writes the registry row, and prints a line that names the place;
- a **hub**, `studio_hub.py hub`, one local server on port `8788` that forwards each call to the
  bridge of the window the call names. The single quick tunnel points at the hub.

The token is shared by every window. It lives in `captures/bridge-secrets.txt` and in the
environment, never in the registry.

## What to install

Nothing new, if the single-window bridge already works for you. The full list:

1. Python 3.11 or newer on the PC (`py -3` runs it).
2. Roblox Studio, signed in, with the place open.
3. Cloudflare's tunnel program: `winget install --id Cloudflare.cloudflared`. Check it with
   `cloudflared --version`.

## Setup, step by step

Do step 1 to 3 once. Do step 4 in each Studio window. Do step 5 whenever you want to check.

1. **Open the first Studio window.** Open the place you want, for example the live BETA place.
   In Studio, turn on **Assistant → MCP Servers → Enable Studio as MCP server**.

2. **Start the hub.** Open a terminal in the `mini-me` folder and run:

   ```powershell
   py -3 scripts\playtest\studio_hub.py hub --tunnel
   ```

   Wait about 15 seconds. Expect these lines:

   ```
   hub: serving every open Studio session on http://127.0.0.1:8788
   hub: starting the tunnel
   ...
   Studio hub is ready. Save these two values in Freebuff:
   ROBLOX_MCP_BRIDGE_URL=https://<random-words>.trycloudflare.com
   ROBLOX_MCP_BRIDGE_TOKEN=<long random text>
   ```

   Copy both lines into **Freebuff → Settings → Project settings → Secrets**. Do not paste them
   into the chat. Leave this terminal open. It is the tunnel.

3. **Check the hub answers.** In a second terminal:

   ```powershell
   py -3 scripts\playtest\mcp_http_bridge.py sessions
   ```

   It prints `0 Studio session(s) open:` and `(no Studio session is open)`. That is correct
   before step 4. The hub is up; no window has joined yet.

4. **Start one bridge for each Studio window.** Keep the Studio window open, then run this in a
   new terminal, once per window:

   ```powershell
   py -3 scripts\playtest\studio_hub.py start
   ```

   Wait about 10 seconds. Expect exactly this shape of line:

   ```
   STUDIO SESSION READY  port=8787  place=103313615111046  universe=987654  name=Hidden Gems
   ```

   The first window gets port `8787`. Later windows take the next free port from `8789`, because
   `8788` is kept for the hub. The place id is read from Studio. If Studio does not report a
   place id for an old build, add a label: `studio_hub.py start --name "Hollow Lanterns"`.
   Leave the terminal open. `Ctrl+C` closes that window's session.

   Repeat for Hollow Lanterns W02 and Lost Meridian W03. You can also double-click
   `scripts\playtest\start_studio.cmd` in each window's folder instead of typing the command.

5. **See what is open.** In any terminal:

   ```powershell
   py -3 scripts\playtest\studio_hub.py sessions
   ```

   Expect one line per window:

   ```
   3 Studio session(s) open:
     port=8787  place=103313615111046  universe=987654  name=Hidden Gems  last seen 2026-12-11T09:12:03Z
     port=8789  place=88551879661322  universe=...  name=Hollow Lanterns W02  last seen ...
     port=8790  place=91217345840369  universe=...  name=Lost Meridian W03  last seen ...
   ```

   From the cloud agent's side, this is the same list:

   ```bash
   python3 scripts/playtest/mcp_http_bridge.py sessions
   ```

## How to address one window

Every bridge command takes `--target`: the place id, the universe id, the port, or part of the
name. The rule is the same everywhere:

- one window open, no target: the call goes to that window;
- several windows open, no target: the call is refused, and the answer lists them;
- several windows open, target given: the call goes to the one window that matches;
- a target that matches two windows: refused, never guessed.

```bash
# a screenshot of Hollow Lanterns only
python3 scripts/playtest/mcp_http_bridge.py look --target 88551879661322 --play --shots 2

# the same for a window you know only by name
python3 scripts/playtest/mcp_http_bridge.py capture --target "Lost Meridian" --play --click-play

# what answers right now
python3 scripts/playtest/mcp_http_bridge.py sessions
```

All commands keep working with one window and no target, so the older single-window notes in
[`visual-capture.md`](visual-capture.md) still apply.

## The tunnel decision, and its trade-off

**One local hub on one port, and one quick tunnel to that port.** Not one tunnel per bridge, and
not a named tunnel with several hostnames.

Why: a free quick tunnel gives one random URL each time it starts. One tunnel per bridge would
mean three random URLs that change on every restart, and you would paste three URLs instead of
one. A named tunnel with several hostnames needs a Cloudflare account and a domain you own. The
hub needs neither, and it keeps the two secrets you already have.

The trade-off, plainly: **the hub is a single point of failure.** If the hub process dies, the
cloud agent loses every window at once, though each bridge still answers on `127.0.0.1` on your
PC. One token also opens every window, so a leaked token is a leak of all of them, not one.
And each cloud call makes one extra local hop through the hub, which costs a few milliseconds.

## What breaks, and what you redo

| What happens | What you see | What you do |
| --- | --- | --- |
| You close a Studio window | That window's launcher prints `session on port 8787 closed` and removes the row | Nothing. The other windows keep working. |
| A launcher dies hard (Task Manager, PC crash) | Its row stays in the registry but stops answering. `sessions` and every call skip it | Run a new launcher for that window. A stale row never receives a call. |
| The tunnel or hub restarts | The public URL changes. Calls fail with `cannot reach the bridge` | Start the hub again, then paste the new `ROBLOX_MCP_BRIDGE_URL` into Freebuff secrets. The token stays the same, so you do not touch `ROBLOX_MCP_BRIDGE_TOKEN`. The windows do not need a restart. |
| You reboot the PC | Nothing is running | Start the hub, then one launcher per Studio window. Paste the new URL once. |
| Studio loses its MCP connection | The launcher prints `the bridge did not answer` | Turn on Assistant → MCP Servers → Enable Studio as MCP server, then start the launcher again. |
| You open a fourth window | No row for it | Run one more launcher. Ports are picked automatically. |

The token is kept in `captures\bridge-secrets.txt`, so a reboot does not invalidate the secrets
you saved. Only the URL line changes, because a quick tunnel is a throwaway address.

Two rules stay: `save_place` is Ctrl+S and never publishes, and you stop the hub when the session
ends, because anyone with the URL and the token can drive Studio.

## What is proven, and how to prove it again

`python3 -m unittest scripts.test.test_multi_studio -v` runs two real bridges on two different
ports, each on its own fake Studio process, then lists them, then sends a `execute_luau` call to
each one and checks that each bridge answered for its own place. It also checks that a call
without a target is refused with both places in the message, that a wrong target on a directly
addressed bridge is refused, that a bad token gets `401`, and that a closed port drops out of the
list.

What it does not prove: a real Studio handshake with three real windows. That needs your PC. The
first real run is the one that shows the three `STUDIO SESSION READY` lines with the three real
place ids.
