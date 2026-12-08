"""Parse Discord commands and turn them into progress replies.

The polling/cursor service lives in :mod:`discord_listener`; this module is pure enough to
test without a network or a state file. It recognises explicit prefixes, direct mentions,
and a conservative set of natural questions, and deliberately ignores ordinary chatter that
merely contains the word "progress".

    !progress / !status   full build, feature and nature report
    !features             recent functionality
    !nature               biomes, landmarks and the day/night cycle
    !help                 command list
"""

from __future__ import annotations

import re
from dataclasses import dataclass
from pathlib import Path
from typing import Any

from . import progress_report

COMMAND_ALIASES = {
    "progress": "progress",
    "status": "progress",
    "report": "progress",
    "update": "progress",
    "updates": "progress",
    "feature": "features",
    "features": "features",
    "changelog": "features",
    "new": "features",
    "nature": "nature",
    "biome": "nature",
    "biomes": "nature",
    "wilds": "nature",
    "map": "nature",
    "help": "help",
    "commands": "help",
    "start": "help",
}

NATURAL_COMMANDS = {
    "progress": "progress",
    "status": "progress",
    "report": "progress",
    "progress report": "progress",
    "status report": "progress",
    "update": "progress",
    "updates": "progress",
    "what's up": "progress",
    "whats up": "progress",
    "how's it going": "progress",
    "hows it going": "progress",
    "how is it going": "progress",
    "what's the progress": "progress",
    "whats the progress": "progress",
    "what is the progress": "progress",
    "give me a progress report": "progress",
    "give me an update": "progress",
    "give me the progress": "progress",
    "show me the progress": "progress",
    "what's new": "features",
    "whats new": "features",
    "what is new": "features",
    "what changed": "features",
    "latest update": "progress",
    "latest updates": "progress",
}

HELP_TEXT = """🌿 **Hidden Gems bot commands**
- `!progress` — build, feature, nature and check report
- `!features` — what changed recently
- `!nature` — biomes, landmarks and the day/night cycle
- `!help` — this message

You can also mention me with `progress`, `features` or `nature`; mentions work even
when prefix commands need Discord's Message Content intent."""


@dataclass(frozen=True)
class Command:
    name: str
    raw: str


def _clean(text: str) -> str:
    return re.sub(r"\s+", " ", text).strip()


def parse_command(
    content: str, *, bot_id: str | None = None, bot_name: str | None = None
) -> Command | None:
    """Recognise a command, a direct mention, or a short natural question.

    Ordinary channel chatter that happens to contain the word "progress" is ignored unless
    it is a recognised phrase, a prefixed command, or addressed to the bot.
    """
    raw = str(content or "").strip()
    if not raw:
        return None

    mentions = re.findall(r"<@!?(\d+)>", raw)
    mentioned = bool(bot_id and any(str(id_) == str(bot_id) for id_ in mentions))
    other_mentions = [id_ for id_ in mentions if str(id_) != str(bot_id)]
    text = re.sub(r"<@!?\d+>", " ", raw)
    text = _clean(text)
    lowered = text.lower().strip(" .,!?:;")

    addressed = mentioned
    if bot_name:
        name = re.escape(bot_name.strip())
        match = re.match(rf"^(?:hey|hi|yo)?\s*{name}\b[\s,:-]*", text, flags=re.IGNORECASE)
        if match:
            addressed = True
            text = text[match.end() :].strip()
            lowered = text.lower().strip(" .,!?:;")
    if not addressed:
        match = re.match(r"^(?:hey|hi|yo)?\s*bot\b[\s,:-]*", text, flags=re.IGNORECASE)
        if match:
            addressed = True
            text = text[match.end() :].strip()
            lowered = text.lower().strip(" .,!?:;")

    prefix = ""
    if text[:1] in "!?/.":
        prefix = text[0]
        text = text[1:].strip()
        lowered = text.lower().strip(" .,!?:;")

    # "<@someone-else> progress" is a conversation mentioning another person, not a
    # command. A prefix or a bot mention still makes the intent explicit.
    if other_mentions and not addressed and not prefix:
        return None

    if not lowered:
        return Command("help", raw) if addressed else None

    words = lowered.split()
    first = words[0]
    name = COMMAND_ALIASES.get(first)
    if name and (prefix or addressed or lowered in NATURAL_COMMANDS):
        return Command(name, raw)
    if name and len(words) <= 3 and lowered.startswith(first + " "):
        # "progress report" and "nature update" are commands without a prefix; a longer
        # sentence such as "progress on the mine is good" stays a normal conversation.
        rest = " ".join(words[1:])
        if rest in {"report", "update", "please", "now"}:
            return Command(name, raw)
    if lowered in NATURAL_COMMANDS:
        return Command(NATURAL_COMMANDS[lowered], raw)
    if addressed:
        return Command("help", raw)
    return None


def handle_message(
    message: dict[str, Any],
    *,
    bot_id: str,
    progress: progress_report.Progress | None = None,
    feed_path: str | Path | None = None,
    bot_name: str | None = None,
) -> str | None:
    """Return the response for one Discord message payload, or None to stay quiet."""
    if not isinstance(message, dict):
        return None
    author = message.get("author")
    if not isinstance(author, dict):
        return None
    if author.get("bot") is True or str(author.get("id") or "") == str(bot_id):
        return None
    command = parse_command(
        str(message.get("content") or ""), bot_id=bot_id, bot_name=bot_name
    )
    if command is None:
        return None
    if progress is None:
        try:
            progress = progress_report.load(feed_path)
        except progress_report.ProgressError:
            return "🌿 The progress feed is temporarily unavailable. Try again in a moment."
    if command.name == "help":
        return HELP_TEXT
    return progress_report.render(progress, command.name)
