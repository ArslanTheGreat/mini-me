"""Thread names shared by pipeline runs and the digest relay.

Discord shows thread names in the channel list, so a bare run id makes ten runs read as ten
timestamps. Both paths name a thread for what it is about and when it ran:

    Hidden Gems — the onboarding notes for the mining loop · 05:50:18 UTC

The stamp is ``HH:MM:SS UTC``, so two runs started in the same minute still differ. A pipeline
run builds the name from the initiative title and its first planned task. The digest relay
reads the same two facts out of the digest it posts (its ``Thread topic:`` line, else its
initiative path and first task row), so the thread looks the same whichever path opened it.
"""

from __future__ import annotations

import re
import time

LEADING_VERBS = {
    "write",
    "draft",
    "propose",
    "create",
    "build",
    "add",
    "implement",
    "design",
    "define",
    "generate",
    "test",
    "document",
    "research",
    "plan",
    "make",
    "wire",
    "extract",
    "review",
    "sketch",
    "distil",
    "distill",
}

# Generic initiative file names say nothing about the run, so the heading wins over them.
GENERIC_STEMS = {"initiative", "proposal", "input", "brief", "idea"}

TASK_ROW = re.compile(r"^\|\s*t\d+\s+(?P<title>[^|]+?)\s*\|", re.MULTILINE)
TOPIC = re.compile(r"^-\s*(?:Thread\s+)?[Tt]opic:\s*(?P<topic>[^\n]+)$", re.MULTILINE)
INITIATIVE = re.compile(r"^-\s*Initiative:\s*(?P<path>[^\n]+)$", re.MULTILINE)
HEADING = re.compile(r"^#\s+(?P<text>[^\n]+)$", re.MULTILINE)
RUN_STAMP = re.compile(r"^\d{8}T\d{6}Z[-_ ]*")


def short_topic(title: str, limit: int = 48) -> str:
    """A thread-sized phrase for what a task is about: "Write the map notes" -> "map notes"."""
    words = str(title or "").strip().split()
    if words and words[0].lower().strip(":,.") in ("set",) and len(words) > 1:
        if words[1].lower() == "up":
            words = words[2:]
        else:
            words = words[1:]
    if len(words) > 1 and words[0].lower().strip(":,.") in LEADING_VERBS:
        words = words[1:]
    text = re.sub(r"\s+", " ", " ".join(words)).strip(" :,.")
    if len(text) > limit:
        text = text[: limit - 1].rstrip(" ,;:") + "…"
    return text or "run"


def thread_name(title: str, topic: str | None = None, *, stamp: str | None = None) -> str:
    """``<title> — <topic> · HH:MM:SS UTC``, capped at Discord's 100-character limit.

    The stamp is reserved first and only the label is truncated: it is the label that can
    afford to lose a few words, and the stamp is what keeps two runs in the same minute apart.
    """
    title = re.sub(r"\s+", " ", str(title or "")).strip() or "run"
    label = f"{title} — {topic}" if topic else title
    label = re.sub(r"\s+", " ", label)
    suffix = f" · {stamp or time.strftime('%H:%M:%S', time.gmtime())} UTC"
    limit = 100 - len(suffix)
    if len(label) > limit:
        label = label[: max(0, limit - 1)].rstrip(" ,;:—-") + "…"
    return clean_thread_name(f"{label}{suffix}")


def clean_thread_name(name: str) -> str:
    """What Discord actually keeps: collapsed whitespace, stripped, 100 characters at most."""
    return re.sub(r"\s+", " ", str(name or "").strip())[:100] or "run"


def title_from_slug(slug: str) -> str:
    """``hidden-gems`` or ``hidden_gems`` -> ``Hidden Gems`` — one title rule for every caller."""
    return re.sub(r"[-_]+", " ", str(slug or "")).strip().title() or "Pipeline"


def _digest_title(text: str) -> str:
    """The initiative a digest belongs to: its `Initiative:` path, else its heading."""
    match = INITIATIVE.search(text)
    if match:
        raw = match.group("path").strip().strip("`\"'")
        stem = re.split(r"[\\/]", raw)[-1]
        stem = re.sub(r"\.(md|markdown|txt)$", "", stem, flags=re.IGNORECASE)
        if stem and stem.lower() not in GENERIC_STEMS:
            return title_from_slug(stem)
    heading = HEADING.search(text)
    if heading:
        trailing = heading.group("text").split("—")[-1].strip()
        trailing = RUN_STAMP.sub("", trailing).strip()
        if trailing:
            return title_from_slug(trailing)
    return "Pipeline"


def _digest_topic(text: str) -> str | None:
    """What the digest says it is about: its `Thread topic:` line, else its first task row.

    A topic line is the run's own topic, written the same way its thread was named, so it is
    used as written. Only a raw task title needs shortening first.
    """
    explicit = TOPIC.search(text)
    if explicit:
        topic = re.sub(r"\s+", " ", explicit.group("topic").strip().strip("`"))
        return topic or None
    match = TASK_ROW.search(text)
    if not match:
        return None
    topic = short_topic(match.group("title"))
    return None if topic == "run" else topic


def digest_thread_name(text: str, *, stamp: str | None = None) -> str:
    """The name a digest relay should give its thread."""
    return thread_name(_digest_title(text), _digest_topic(text), stamp=stamp)
