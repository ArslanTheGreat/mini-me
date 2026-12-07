#!/usr/bin/env python3
"""Operator CLI for the Lead OS Discord bot.

    python3 scripts/discord.py setup
    python3 scripts/discord.py post --department roblox --text "prototype builds"
    python3 scripts/discord.py post-digest digests/<run>.md --department roblox --thread <run-id>
    python3 scripts/discord.py alert --department roblox --kind spend --text "cap hit"

`setup` creates the "Lead HQ" category and one text channel per Shield department, then
stores the ids in `state/discord/channels.json`. Each run gets its own public thread inside
its department channel. `--dry-run` prints the requests it would make and needs no token.

Bot setup: invite the bot with the `bot` scope and the Send Messages, Create Public Threads
and Manage Channels permissions; set `DISCORD_BOT_TOKEN` and `DISCORD_GUILD_ID` in `.env`.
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

from lib import discord_bot  # noqa: E402

EXIT_OK = 0
EXIT_ERROR = 1
EXIT_CONFIG = 2
EXIT_UNCONFIGURED = 3


def _require(args: argparse.Namespace) -> bool:
    if args.dry_run or discord_bot.configured():
        return True
    print(
        f"error: Discord is not configured. Set {discord_bot.TOKEN_ENV} and "
        f"{discord_bot.GUILD_ENV} in .env, or pass --dry-run.",
        file=sys.stderr,
    )
    return False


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
    return client.post_digest(
        args.path,
        department=args.department,
        run_id=args.thread,
        thread=not args.no_thread,
    )


def cmd_alert(args: argparse.Namespace, client: discord_bot.Discord) -> dict:
    return client.alert(args.department, args.text, kind=args.kind)


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="discord", description="Post Lead OS runs and alerts to Discord"
    )
    parser.add_argument("--state", help="override state/discord/channels.json")
    parser.add_argument("--category", default=discord_bot.DEFAULT_CATEGORY)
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
    digest.add_argument("--thread", help="thread name, usually the run id")
    digest.add_argument("--no-thread", action="store_true", help="post into the channel")
    digest.set_defaults(func=cmd_post_digest)

    alert = sub.add_parser("alert", help="short high-signal notification")
    alert.add_argument("--department", required=True)
    alert.add_argument("--text", required=True)
    alert.add_argument(
        "--kind", choices=sorted(discord_bot.ALERT_PREFIXES), default="info"
    )
    alert.set_defaults(func=cmd_alert)
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    if not _require(args):
        return EXIT_UNCONFIGURED
    try:
        client = discord_bot.Discord(
            state_path=args.state, dry_run=args.dry_run, category=args.category
        )
        result = args.func(args, client)
    except discord_bot.DiscordError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return EXIT_UNCONFIGURED if "is not set" in str(exc) else EXIT_ERROR

    _show_plan(client)
    if result is not None:
        print(json.dumps(result, indent=2))
    return EXIT_OK


if __name__ == "__main__":
    raise SystemExit(main())
