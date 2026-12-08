# Operator notes

Things that are not obvious from the code, including the decisions and why they went that
way. Read this before the first real night.

## Decisions

- **The shield became a policy mode, not a removal.** `autopilot` (the shipped default)
  executes publish, upload and purchase after review and journals each attempt;
  `strict` demands a single-use token. Deleting the gate would have removed the audit trail
  and the caps with it. What stayed enforced in *both* modes: spend caps and halts,
  prohibited actions, unknown departments or actions, and simulation-only trading.
- **A digest is a claim, so it must say what it did not prove.** Every report has a
  "not proven" section: no playtest backend, missing key, skipped source. A missing tool is
  `skipped`, never `passed`.
- **Playtest uses Studio's own MCP server.** `mcp` hands the place to Roblox Studio through
  an MCP-capable model client, which plays it, sees the viewport through `screen_capture`
  and reads `get_console_output`. If that client's model is multimodal, no separate vision
  model is needed. The older PowerShell + ffmpeg harness remains as the fallback.
- **Spend is priced from the route, not estimated globally.** `pricing.input_usd_per_1k_tokens`
  and `output…` sit in `config/routing_config.json`; tokens are estimated at chars/4. Shipped
  rates are `0` because the planned tiers are flat-rate or local — set real list prices for
  any metered model, or a live run will journal `spend_pricing_missing` and show $0.
- **Short-form research is YouTube Shorts only.** TikTok and Instagram have no public trends
  API without approved research access, so they are recorded as skipped, never scraped.
- **Discord mirrors the Shield departments.** One channel per department means the
  notification surface cannot drift from the policy: `roblox`, `ai-videos`, `clipping`,
  `tiktok-shop`, `trading`. Every pipeline run opens one thread in its channel and posts its
  playtest verdict, publish result, halt and final report into that thread, so the channel
  itself stays quiet and a run reads as one conversation. A single progress message marks the
  plan, the materialized files and the build check; `build_shot.py` adds an edit-mode
  screenshot of the verified build when no playtest runs; and the playtest's screenshots or
  clip are uploaded as attachments, so "how far along is it" is answerable from Discord.
- **Discord also answers progress questions.** `scripts/discord.py listen` uses the REST
  message endpoints (no gateway dependency) to answer `!progress`, `!features`, `!nature`,
  `!help`, direct mentions, and short natural questions such as "what's the progress?". The
  report reconciles `BUILD_VERSION` in `Boot.luau` with the newest **matching** successful
  publish in the append-only ledger, and takes the newer of the feed's place version and that
  publish; a lagging journal never downgrades a build. With `--post-changes`, the listener
  posts a short update whenever that feed or the project README changes, naming only the
  entries that actually changed; it does not post on a timer just to fill the channel.
- **Dry runs are silent.** A `--dry-run` pipeline journals `discord_skipped` instead of
  posting, and never touches a credential.
- **A halted queue stops the pipeline.** Earlier, a queue that halted on a cap or an
  escalation still let the pipeline verify and publish a partial build, then report
  `complete`. It now stops with the halt reason and posts it.
- **Autonomy is a project rule, not a remembered favour.** `AGENTS.md` and `CLAUDE.md` now
  carry the default-to-done contract, and `scripts/maintain.py` makes the routine part
  checkable: feed, rendered report, mirrored test count and first-party local links. The
  agent runs `--write` after a test-count change and `--check` before finishing; the operator
  does not have to ask for docs upkeep. `docs/tooling.md` records the evaluated GitHub tools.
- **No third-party service was adopted for research.** A news API was evaluated and
  rejected: news-only, paid, and a poor fit for game trends. The live sources are Roblox's
  own discovery endpoints, GitHub, and YouTube.

## Environment

Everything is optional; a missing key downgrades a stage to `skipped` with a reason.

| Variable | Unlocks |
|---|---|
| `LEAD_ORCHESTRATOR_CMD`, `LEAD_TIER1_CMD`, `LEAD_TIER2_CMD` | Live model runs (`{model}`, `{prompt_file}` placeholders) |
| `DISCORD_BOT_TOKEN`, `DISCORD_GUILD_ID`, `DISCORD_CATEGORY` | Channel setup, per-run threads, pipeline posts |
| `LEAD_DISCORD_WEBHOOK` | The older single-webhook digest relay |
| `ROBLOX_API_KEY`, `ROBLOX_UNIVERSE_ID`, `ROBLOX_PLACE_ID` | Open Cloud publish (scope `universe-places:write`); add the two Luau Execution scopes to boot/inspect the published place with `scripts/roblox_inspect.py` |
| `YOUTUBE_API_KEY` | Optional live YouTube Data API (research also works keyless through the unofficial yt-dlp metadata search / the GitHub snapshot) |
| `GITHUB_TOKEN` | Higher GitHub rate limit (research works unauthenticated) |
| `LEAD_YTDLP_CMD` | Optional yt-dlp command override for keyless YouTube search |
| `LEAD_MCP_PLAYTEST_CMD` | The MCP playtest backend |
| `LEAD_VISION_CMD` | The capture-review fallback backend |
| `LEAD_DASHBOARD_TOKEN` | The localhost operator panel |

Secrets live in `.env`, which is gitignored and never read into the journal or logs.

## Gotchas

1. **Neither playtest backend runs on Linux.** Studio and the PowerShell recorder are Windows
   only, and Studio's MCP server speaks stdio on that machine, so a Linux run cannot playtest
   locally. The pipeline reports `playtest_unavailable` rather than guessing; reaching a
   remote client needs a wrapper that brings the captures back — see
   [`docs/roblox-setup.md`](roblox-setup.md) §2.6.
2. **The MCP client must be multimodal**, and Roblox Studio's MCP server must already be
   configured for it. The command template feeds the prompt in on stdin —
   `sh -c "cat {prompt_file} | claude -p"` — because `{prompt_file}` is a *path*: putting it
   straight on the command line would hand the client a filename instead of the prompt. The
   pipeline writes that prompt to tell the client to run the playtest and return JSON.
3. **Discord setup runs once.** `python3 scripts/discord.py setup` writes
   `state/discord/channels.json`; it is idempotent and reuses channels by name under the
   category. The mapping is local state, not committed.
4. **Thread names say what the run is about.** A pipeline thread is named
   `<initiative> — <first task, leading verb stripped> · HH:MM:SS UTC`, e.g.
   `Hidden Gems — the onboarding notes for the mining loop · 05:50:18 UTC`, falling back to
   `<initiative> · HH:MM:SS UTC` when the plan halts before a task is known. The seconds keep
   two runs started in the same minute distinct, and a re-post for the same run creates a
   second thread rather than editing the first. The `discord.py post-digest --thread` relay
   derives the same kind of name from the digest — its `- Thread topic:` line, else its
   `Initiative:` path and first task row, else its heading — stamped when it posts. Pipeline
   reports carry that `- Thread topic:` line so a relayed report gets the same topic the live
   run had; reports written before it existed fall back to the initiative name and the time.
5. **`--notify` is separate from the Discord bot.** The pipeline only relays each run's
   overnight digest when you pass `--notify`; the overnight runner relays by default and
   `--no-notify` turns it off. The pipeline's own report, verdict, publish and halt posts
   go out whenever the bot is configured.
6. **The dashboard reads two state trees** — `state/runs` and `state/pipeline/runs` — because
   overnight runs and pipeline runs write to different places.
7. **The ledger is append-only by trigger.** If you need to correct a record, add an event;
   do not try to UPDATE the table.
8. **Tools live in `.tools/`** (42 MB, gitignored): rojo 7.7.1, luau/luau-analyze 0.749,
   selene 0.33.0. `scripts/setup_tools.sh` re-downloads them.
9. **A publish `409 Server is busy` means Studio has the place open.** Open Cloud refuses to
   overwrite a place while a Studio or Team Create session holds it; the lock can linger about
   20 minutes after the place closes. Close the place in Studio and retry. `actions.py` appends
   that hint to the 409 error; the pipeline still stops rather than retrying automatically. The
   Hidden Gems publish on 2026-12-07 failed three times this way and succeeded on the fourth
   request after the lock cleared (version 7; later passes published versions 10–12). The
   counter advanced twice between 7 and 10 (versions 8–9); the action log records no successful
   publish for those numbers, so they are not attributed to a build.

## Costs

- Caps are per department, per month, enforced in code: roblox $25, ai-videos $20, clipping
  $10, tiktok-shop $25, trading $5. Ad credits exist only for roblox (200/month, 20/day) and
  are off until a playthrough sign-off is logged.
- Flat-rate tiers ($0 API) and local models do not consume the cap; only metered calls at
  configured prices do.
- Hitting a cap freezes the department until `python3 scripts/lead.py resume --department …`.

## First real night

1. `cp .env.example .env` and fill the keys you actually have.
2. `python3 scripts/setup_tools.sh` (once), then `python3 scripts/discord.py setup` (once).
3. `python3 scripts/lead.py init` and `python3 scripts/lead.py status` — confirm mode, caps
   and no stale halts.
4. One dry run end to end: `python3 scripts/pipeline.py run initiatives/hidden-gems.md --dry-run`.
5. One real run with models, playtest and publish:
   `python3 scripts/pipeline.py run initiatives/hidden-gems.md --playtest --publish`.
6. Check the run's thread in its department channel: verdict, publish result, report. Check
   `journal/log.md` for the same events.
7. Start the progress listener in a supervised process (it answers the bot commands and
   announces feed changes): `bash scripts/discord-service.sh`, or let `bash scripts/lead-hq.sh`
   start it in the `discord` tmux window. Post the current report once with
   `python3 scripts/discord.py progress --post`.

## Known gaps

- The Discord listener is an operator-run long poll, not a gateway service: `bash
  scripts/discord-service.sh` runs it under `supervise.py`, and `scripts/lead-hq.sh` adds a
  `discord` tmux window when credentials are configured. It has progress commands, but no
  approve/halt/resume commands yet. Prefix commands need Discord's Message Content intent;
  direct mentions work without it. The live server has only bot-authored messages so far, so
  the user-message path is unit-tested rather than live-proven; a webhook test was marked as a
  bot and correctly ignored.
- `pipeline.py` has no `resume`; only the overnight queue does. A stopped pipeline is re-run.
- The report is posted as messages, not as a file attachment.
- A failed publish stops the run; there is no automatic retry with backoff.
- Phase-2 departments are playbooks and caps only — no scripts yet.
