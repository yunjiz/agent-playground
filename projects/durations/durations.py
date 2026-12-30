"""Parse and format short durations such as '1h30m'."""
import re

UNITS = {"h": 3600, "m": 60, "s": 1}

VALID = re.compile(r"(?:\d+[hms])+")


def parse(text):
    """Return the number of seconds in a string like '1h30m' or '45s'."""
    if not VALID.fullmatch(text):
        raise ValueError(f"invalid duration: {text!r}")
    total = 0
    for value, unit in re.findall(r"(\d+)([hms])", text):
        total += int(value) * UNITS[unit]
    return total


def format(seconds):
    """Format a number of seconds as a short duration like '1h30m'."""
    if not isinstance(seconds, int) or isinstance(seconds, bool):
        raise ValueError(f"seconds must be an integer, got {seconds!r}")
    if seconds < 0:
        raise ValueError(f"seconds must be non-negative, got {seconds}")
    hours, rem = divmod(seconds, UNITS["h"])
    minutes, secs = divmod(rem, UNITS["m"])
    parts = []
    if hours:
        parts.append(f"{hours}h")
    if minutes:
        parts.append(f"{minutes}m")
    if secs or not parts:
        parts.append(f"{secs}s")
    return "".join(parts)
