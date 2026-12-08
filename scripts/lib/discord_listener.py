"""The REST polling service behind the Discord progress bot.

Discord's gateway needs a persistent WebSocket; the Lead OS stays stdlib-only, so this loop
polls only the channels it is told about, advances a local cursor, answers commands from
:mod:`discord_commands`, and can announce a feed change. The state file is deliberately
separate from `state/discord/channels.json`, which names the department channels.
"""

from __future__ import annotations

import json
import time
from pathlib import Path
from typing import Any, Callable, Iterable

from . import discord_bot, journal, progress_report
from .discord_commands import handle_message

ROOT = Path(__file__).resolve().parents[2]
STATE_PATH = ROOT / "state" / "discord" / "listen.json"
DEFAULT_INTERVAL = 5.0


def load_state(path: str | Path | None = None) -> dict[str, Any]:
    target = Path(path) if path else STATE_PATH
    try:
        data = json.loads(target.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return {}
    if not isinstance(data, dict):
        return {}
    if not isinstance(data.get("channels"), dict):
        data["channels"] = {}
    return data


def save_state(state: dict[str, Any], path: str | Path | None = None) -> None:
    target = Path(path) if path else STATE_PATH
    target.parent.mkdir(parents=True, exist_ok=True)
    payload = dict(state)
    payload["updated_at"] = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())
    temporary = target.with_suffix(target.suffix + ".tmp")
    temporary.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
    temporary.replace(target)


def _message_id(message: dict[str, Any]) -> int:
    try:
        return int(str(message.get("id") or "0"))
    except ValueError:
        return 0


def _cursor(messages: Iterable[dict[str, Any]]) -> str:
    return str(max((_message_id(message) for message in messages), default=0))


def _log(
    kind: str,
    summary: str,
    *,
    db_path: str | Path | None = None,
    md_path: str | Path | None = None,
    payload: dict[str, Any] | None = None,
) -> None:
    try:
        journal.log_event(
            kind,
            summary,
            actor="discord",
            department="roblox",
            payload=payload,
            db_path=db_path,
            md_path=md_path,
        )
    except Exception:
        # Chat must not stop because the ledger is unavailable; the caller still sees the post.
        pass


def _initialise(
    client: discord_bot.Discord,
    channels: list[str],
    state: dict[str, Any],
    *,
    progress: progress_report.Progress | None,
    post_changes: bool,
    log: Callable[[str], None],
) -> None:
    state.setdefault("channels", {})
    for channel in channels:
        if channel in state["channels"]:
            continue
        latest = client.messages(channel, limit=1)
        state["channels"][channel] = _cursor(latest)
        log(f"watching {channel} from message {state['channels'][channel] or 'start'}")
    if post_changes and progress is not None:
        saved = state.get("feed")
        ready = (
            isinstance(saved, dict)
            and "checks" in saved
            and "build_version" in saved
            and "place_version" in saved
        )
        # Migrate a pre-metadata snapshot silently: it is not a new feature, and the old
        # first-feature fallback would post a false update.
        if not state.get("signature") or not ready:
            state["signature"] = progress.signature
            state["feed"] = progress_report.snapshot(progress)


def serve(
    client: discord_bot.Discord,
    *,
    channel_ids: list[str],
    interval: float = DEFAULT_INTERVAL,
    state_path: str | Path | None = None,
    feed_path: str | Path | None = None,
    once: bool = False,
    post_changes: bool = False,
    cooldown: float = 15.0,
    max_cycles: int | None = None,
    sleep: Callable[[float], None] = time.sleep,
    log: Callable[[str], None] = print,
    db_path: str | Path | None = None,
    md_path: str | Path | None = None,
) -> dict[str, Any]:
    """Poll the configured channels and answer commands.

    ``once`` performs the initial cursor read plus one poll, which is useful as a live
    credential check without leaving a process behind. ``post_changes`` announces a short
    update when the progress feed changes, never on a fixed cadence. ``cooldown`` suppresses
    a second reply to the same user for that many seconds; zero disables the throttle.
    """
    channels = [str(channel) for channel in channel_ids if str(channel).strip()]
    if not channels:
        raise ValueError("serve needs at least one channel id")
    me = client.me()
    bot_id = str(me.get("id") or "")
    bot_name = str(me.get("username") or "Lead")
    if not bot_id:
        raise discord_bot.DiscordError("Discord returned no bot user id")

    state = load_state(state_path)
    progress: progress_report.Progress | None = None
    try:
        progress = progress_report.load(feed_path)
    except progress_report.ProgressError as exc:
        log(f"progress feed unavailable: {exc}")

    _initialise(
        client,
        channels,
        state,
        progress=progress,
        post_changes=post_changes,
        log=log,
    )
    save_state(state, state_path)
    _log(
        "discord_listener_started",
        f"watching {len(channels)} channel(s)",
        db_path=db_path,
        md_path=md_path,
        payload={"channels": channels, "post_changes": post_changes},
    )
    log(
        f"listening as {bot_name} on {len(channels)} channel(s)"
        + (" with progress announcements" if post_changes else "")
    )

    commands = 0
    announcements = 0
    cycles = 0
    last_answer: dict[str, float] = {}
    while True:
        cycles += 1
        try:
            progress = progress_report.load(feed_path)
        except progress_report.ProgressError as exc:
            log(f"progress feed unavailable: {exc}")
            progress = None

        if post_changes and progress is not None:
            previous = str(state.get("signature") or "")
            if previous and previous != progress.signature:
                previous_feed = state.get("feed") if isinstance(state.get("feed"), dict) else None
                if progress_report.should_announce(progress, previous_feed):
                    notice = progress_report.digest(progress, previous_feed)
                    try:
                        for channel in channels:
                            client.send_text(channel, notice)
                    except discord_bot.DiscordError as exc:
                        log(f"progress announcement failed: {exc}")
                        _log(
                            "discord_announce_error",
                            str(exc)[:300],
                            db_path=db_path,
                            md_path=md_path,
                        )
                        if once:
                            raise
                    else:
                        announcements += 1
                        state["signature"] = progress.signature
                        state["feed"] = progress_report.snapshot(progress)
                        save_state(state, state_path)
                        _log(
                            "discord_progress_announced",
                            "progress feed changed; posted a short update",
                            db_path=db_path,
                            md_path=md_path,
                            payload={"channels": channels, "place_version": progress.place_version},
                        )
                        log(f"posted a progress update for place {progress.place_version}")
                else:
                    state["signature"] = progress.signature
                    state["feed"] = progress_report.snapshot(progress)
                    save_state(state, state_path)
                    log("progress changed without a material update; recorded silently")
            elif not previous:
                state["signature"] = progress.signature
                state["feed"] = progress_report.snapshot(progress)

        try:
            for channel in channels:
                after = str(state.get("channels", {}).get(channel) or "")
                messages = client.messages(channel, after=after or None, limit=50)
                for message in sorted(messages, key=_message_id):
                    response = handle_message(
                        message,
                        bot_id=bot_id,
                        bot_name=bot_name,
                        progress=progress,
                    )
                    if response is not None:
                        author_id = str((message.get("author") or {}).get("id") or "")
                        now = time.monotonic()
                        last = last_answer.get(author_id)
                        cooling = (
                            cooldown > 0
                            and author_id
                            and last is not None
                            and now - last < cooldown
                        )
                        if not cooling:
                            client.send_text(channel, response)
                            commands += 1
                            if author_id:
                                last_answer[author_id] = now
                            _log(
                                "discord_command_answered",
                                "answered a progress command",
                                db_path=db_path,
                                md_path=md_path,
                                payload={
                                    "channel": channel,
                                    "command": response.splitlines()[0][:80],
                                },
                            )
                    new_cursor = _message_id(message)
                    if new_cursor > int(str(state["channels"].get(channel) or "0")):
                        state["channels"][channel] = str(new_cursor)
                save_state(state, state_path)
        except discord_bot.DiscordError as exc:
            log(f"Discord poll failed: {exc}")
            _log(
                "discord_listener_error",
                str(exc)[:300],
                db_path=db_path,
                md_path=md_path,
            )
            if once:
                raise

        if once or (max_cycles is not None and cycles >= max_cycles):
            break
        sleep(max(1.0, float(interval)))

    summary = {
        "cycles": cycles,
        "channels": channels,
        "commands": commands,
        "announcements": announcements,
        "last_ids": dict(state.get("channels", {})),
        "signature": state.get("signature", ""),
    }
    _log(
        "discord_listener_stopped",
        f"stopped after {cycles} cycle(s), {commands} command(s)",
        db_path=db_path,
        md_path=md_path,
        payload=summary,
    )
    return summary
