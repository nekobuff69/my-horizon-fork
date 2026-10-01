"""Local-time helpers for reader-facing dates and timestamps.

Horizon labels daily reports with the machine's local calendar date so a
briefing generated at 00:30 local time is dated for the day the reader is
in, not the previous UTC day. Machine timestamps (run IDs, ISO metrics,
epoch times) intentionally stay in UTC.
"""

from datetime import datetime


def local_now() -> datetime:
    """Timezone-aware current time in the system's local timezone."""
    return datetime.now().astimezone()


def local_today_str() -> str:
    """Current local date as YYYY-MM-DD."""
    return local_now().strftime("%Y-%m-%d")
