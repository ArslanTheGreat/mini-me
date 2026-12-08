#!/usr/bin/env python3
"""Operator CLI for the Lead OS Discord bot.

    python3 scripts/discord.py setup
    python3 scripts/discord.py progress --department roblox --post
    python3 scripts/discord.py progress --focus nature
    python3 scripts/discord.py listen --department roblox --post-changes
    python3 scripts/discord.py post --department roblox --text "prototype builds"
    python3 scripts/discord.py post-digest digests/<run>.md --department roblox --thread
    python3 scripts/discord.py alert --department roblox --kind spend --text "cap hit"

`setup` creates the "Lead HQ" category and one text channel per Shield department, then
stores the ids in `state/discord/channels.json`. Each run gets its own public thread inside
its department channel. `progress` renders the live build/place/nature report and `listen`
answers `!progress`, `!features`, `!nature` and `!help`; `--post-changes` also announces a
short update whenever the progress feed changes. `--dry-run` prints the requests it would
make and needs no token.

Bot setup: invite the bot with the `bot` scope and the View Channels, Send Messages, Send
Messages in Threads, Read Message History, Create Public Threads and Manage Channels
permissions; set `DISCORD_BOT_TOKEN` and `DISCORD_GUILD_ID` in `.env`.
Never commit or paste the token — it is read from the environment only.

Exit codes: 0 ok, 1 Discord refused / unreachable, 2 usage, 3 not configured.
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from lib import discord_bot, discord_listener, env, journal, progress_report  # noqa: E402

EXIT_OK = 0
EXIT_ERROR = 1
EXIT_CONFIG = 2
EXIT_UNCONFIGURED = 3


def _show_plan(client: discord_bot.Discord) -> None:
    for item in client.planned:
        payload = item.get("payload") if isinstance(item.get("payload"), dict) else {}
        name = payload.get("name") if payload else None
        print(f"plan: {item['method']} {item['path']}" + (f" ({name})" if name else ""))


def cmd_setup(args: argparse.Namespace, client: discord_bot.Discord) -> dict:
    return client.setup()


def cmd_post(args: argparse.Namespace, client: discord_bot.Discord) -> dict:
    return client.post_text(args.department, args.text)


def cmd_post_digest(args: argparse.Namespace, client: discord_bot.Discord) -> dict:
    return client.post_digest(args.path, department=args.department, thread=args.thread)


def cmd_alert(args: argparse.Namespace, client: discord_bot.Discord) -> dict:
    return client.alert(args.department, args.text, kind=args.kind)


def cmd_progress(args: argparse.Namespace, client: discord_bot.Discord) -> dict | None:
    progress = progress_report.load(args.feed)
    text = progress_report.render(progress, args.focus)
    if args.json:
        print(json.dumps(progress.as_dict(), indent=2))
    else:
        print(text)
    if not args.post:
        return None
    result = client.post_text(args.department, text)
    if not client.dry_run:
        journal.log_event(
            "discord_progress_posted",
            f"posted {progress.project} build {progress.build_version} progress report",
            actor="discord",
            department=args.department,
            payload={
                "place_version": progress.place_version,
                "focus": args.focus,
                "messages": len(result.get("message_ids") or []),
            },
        )
    return result


def cmd_listen(args: argparse.Namespace, client: discord_bot.Discord) -> dict:
    channels = list(args.channel or [])
    departments = list(args.department or [])
    if not channels:
        departments = departments or ["roblox"]
        channels = [client.channel_for(department) for department in departments]
    if client.dry_run:
        print(
            "plan: listen "
            + ", ".join(channels)
            + (" with progress announcements" if args.post_changes else "")
        )
        return {"dry_run": True, "channels": channels}
    return discord_listener.serve(
        client,
        channel_ids=channels,
        interval=args.interval,
        state_path=args.listen_state,
        feed_path=args.feed,
        once=args.once,
        post_changes=args.post_changes,
        cooldown=args.cooldown,
    )


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="discord", description="Post Lead OS runs and alerts to Discord"
    )
    parser.add_argument("--state", help="override state/discord/channels.json")
    parser.add_argument("--dry-run", action="store_true", help="print requests, send nothing")
    sub = parser.add_subparsers(dest="command", required=True)

    setup = sub.add_parser("setup", help="create the category and department channels")
    setup.set_defaults(func=cmd_setup)

    post = sub.add_parser("post", help="post a message to a department channel")
    post.add_argument("--department", required=True)
    post.add_argument("--text", required=True)
    post.set_defaults(func=cmd_post)

    digest = sub.add_parser("post-digest", help="post a digest into a per-run thread")
    digest.add_argument("path")
    digest.add_argument("--department", required=True)
    digest.add_argument(
        "--thread",
        action="store_true",
        help="post into a new thread named for the digest's initiative and first task",
    )
    digest.set_defaults(func=cmd_post_digest)

    alert = sub.add_parser("alert", help="short high-signal notification")
    alert.add_argument("--department", required=True)
    alert.add_argument("--text", required=True)
    alert.add_argument(
        "--kind", choices=sorted(discord_bot.ALERT_PREFIXES), default="info"
    )
    alert.set_defaults(func=cmd_alert)

    progress = sub.add_parser("progress", help="render or post the build/nature progress report")
    progress.add_argument("--department", default="roblox")
    progress.add_argument("--focus", choices=progress_report.FOCUSES, default="progress")
    progress.add_argument("--post", action="store_true", help="send it to the department channel")
    progress.add_argument(
        "--json", action="store_true", help="print the structured feed instead of the report"
    )
    progress.add_argument("--feed", help="override projects/hidden-gems/progress.json")
    progress.set_defaults(func=cmd_progress)

    listen = sub.add_parser("listen", help="answer bot commands and announce progress changes")
    listen.add_argument("--department", action="append", help="department channel to watch")
    listen.add_argument("--channel", action="append", help="explicit channel id to watch")
    listen.add_argument("--interval", type=float, default=discord_listener.DEFAULT_INTERVAL)
    listen.add_argument("--once", action="store_true", help="read one batch and exit")
    listen.add_argument(
        "--post-changes",
        action="store_true",
        help="post a short update when the progress feed changes",
    )
    listen.add_argument(
        "--cooldown",
        type=float,
        default=15.0,
        help="seconds before the same user can trigger another reply (0 disables)",
    )
    listen.add_argument("--listen-state", help="override state/discord/listen.json")
    listen.add_argument("--feed", help="override projects/hidden-gems/progress.json")
    listen.set_defaults(func=cmd_listen)
    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    try:
        client = discord_bot.Discord(state_path=args.state, dry_run=args.dry_run)
        result = args.func(args, client)
    except discord_bot.DiscordConfigError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return EXIT_UNCONFIGURED
    except progress_report.ProgressError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return EXIT_CONFIG
    except (discord_bot.DiscordError, ValueError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return EXIT_ERROR

    _show_plan(client)
    if result is not None:
        print(json.dumps(result, indent=2))
    return EXIT_OK


if __name__ == "__main__":
    env.load()
    raise SystemExit(main())
