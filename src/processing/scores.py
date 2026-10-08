"""Score distribution summaries for analyzed items."""

from typing import Any


SCORE_BUCKETS = ("0-2", "3-4", "5-6", "7-8", "9-10")


def score_distribution(items: list[Any]) -> dict[str, int]:
    """Count analyzed items per rubric bucket, plus an ``unscored`` bucket.

    Items whose analysis is missing or whose score is null land in
    ``unscored``; they can never pass a profile threshold, so this bucket is
    the first thing to check when a run selects far fewer items than expected.
    """
    buckets = {"unscored": 0, **{bucket: 0 for bucket in SCORE_BUCKETS}}
    for item in items:
        analysis = item.processing.analysis if item.processing else None
        if not analysis or analysis.score is None:
            buckets["unscored"] += 1
            continue
        score = float(analysis.score)
        if score < 3:
            buckets["0-2"] += 1
        elif score < 5:
            buckets["3-4"] += 1
        elif score < 7:
            buckets["5-6"] += 1
        elif score < 9:
            buckets["7-8"] += 1
        else:
            buckets["9-10"] += 1
    return buckets


def format_score_distribution(buckets: dict[str, int]) -> str:
    """Render a distribution as a compact ``label=count`` summary line."""
    return " ".join(f"{name}={count}" for name, count in buckets.items())