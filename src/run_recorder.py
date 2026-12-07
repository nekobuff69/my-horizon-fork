"""Per-run artifact recording for CLI pipeline runs.

The MCP service persists its own stage artifacts under ``data/mcp-runs``. The
CLI path had no equivalent, so a completed daily run left nothing behind except
the rendered Markdown: scores of rejected items, filter decisions, and analysis
failures were all discarded. This module records the same stages plus the
diagnostics needed to tune profile thresholds after the fact.
"""

from __future__ import annotations

import logging
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

from .models import ContentItem
from .processing.scores import format_score_distribution, score_distribution
from .run_store import RunStore

logger = logging.getLogger(__name__)


@dataclass
class FilterDiagnostics:
    """Why items failed the profile filter, split by reason."""

    below_threshold: int = 0
    unscored: int = 0
    missing_analysis: int = 0
    near_miss_admitted: int = 0
    rejected_titles: list[str] = field(default_factory=list)
    near_miss_titles: list[str] = field(default_factory=list)

    def as_dict(self, limit: int = 20) -> dict[str, Any]:
        return {
            "below_threshold": self.below_threshold,
            "unscored": self.unscored,
            "missing_analysis": self.missing_analysis,
            "near_miss_admitted": self.near_miss_admitted,
            "rejected_titles": self.rejected_titles[:limit],
            "near_miss_titles": self.near_miss_titles[:limit],
        }


class RunRecorder:
    """Write stage artifacts and filter diagnostics for a single CLI run."""

    def __init__(self, runs_root: Path, enabled: bool = True) -> None:
        self.enabled = enabled
        self._store = RunStore(runs_root) if enabled else None
        self.run_id: str | None = None

    def start(self, meta: dict[str, Any]) -> str | None:
        """Create the run directory and record run-level metadata."""
        if self._store is None:
            return None
        self.run_id = self._store.create_run()
        self._store.update_meta(self.run_id, meta)
        logger.info("run %s started: %s", self.run_id, meta)
        return self.run_id

    def record_fetch_report(self, report: dict[str, Any]) -> None:
        """Record per-source fetch outcomes so source failures are attributable."""
        run_id = self._require_run()
        if run_id is None:
            return
        self._store.update_meta(run_id, {"fetch_report": report})
        logger.info(
            "fetch report: %s",
            " ".join(
                f"{entry.get('source')}={entry.get('status')}({entry.get('item_count')})"
                for entry in report.get("sources", [])
            )
            or "no sources reported",
        )

    def record_analysis_failure(
        self, *, model: str, attempted: int, first_failure: str
    ) -> None:
        """Record that no item could be analyzed, so the run stopped."""
        run_id = self._require_run()
        if run_id is None:
            return
        self._store.update_meta(
            run_id,
            {
                "status": "analysis_failed",
                "analysis_failure": {
                    "model": model,
                    "attempted": attempted,
                    "first_failure": first_failure,
                },
            },
        )

    def _require_run(self) -> str | None:
        if self._store is None or self.run_id is None:
            return None
        return self.run_id

    def record_stage(self, stage: str, items: list[ContentItem]) -> None:
        """Persist every item of a stage, including items that were filtered out."""
        run_id = self._require_run()
        if run_id is None:
            return
        payload = [item.model_dump(mode="json") for item in items]
        self._store.save_items(run_id, stage, payload)
        logger.info("run %s recorded stage %s with %d items", run_id, stage, len(payload))

    def record_scores(self, items: list[ContentItem]) -> dict[str, int]:
        """Record the analyzed stage and its score distribution."""
        self.record_stage("scored", items)
        buckets = score_distribution(items)
        run_id = self._require_run()
        if run_id is not None:
            self._store.update_meta(
                run_id,
                {
                    "scored_count": len(items),
                    "score_distribution": buckets,
                },
            )
        logger.info(
            "score distribution: %s",
            format_score_distribution(buckets),
        )
        return buckets

    def record_filtering(
        self,
        diagnostics: FilterDiagnostics,
        *,
        items: list[ContentItem],
        threshold_count: int,
        topic_dedup_count: int,
        topic_dedup_removed: int,
        selected_count: int,
        near_miss_count: int = 0,
    ) -> None:
        """Persist the selected items and the reasons the rest were dropped."""
        self.record_stage("filtered", items)
        run_id = self._require_run()
        if run_id is None:
            return
        self._store.update_meta(
            run_id,
            {
                "selected_count": selected_count,
                "threshold_count": threshold_count,
                "topic_dedup_count": topic_dedup_count,
                "topic_dedup_removed": topic_dedup_removed,
                "near_miss_count": near_miss_count,
                "filter_diagnostics": diagnostics.as_dict(),
            },
        )
        logger.info(
            "filter diagnostics: kept=%d below_threshold=%d unscored=%d "
            "missing_analysis=%d topic_dedup_removed=%d near_miss_admitted=%d",
            selected_count,
            diagnostics.below_threshold,
            diagnostics.unscored,
            diagnostics.missing_analysis,
            topic_dedup_removed,
            diagnostics.near_miss_admitted,
        )

    def record_meta(self, payload: dict[str, Any]) -> None:
        """Merge run-level metadata, such as delivery or publish results."""
        run_id = self._require_run()
        if run_id is None:
            return
        self._store.update_meta(run_id, payload)

    def record_summary(self, language: str, markdown: str) -> None:
        run_id = self._require_run()
        if run_id is not None:
            self._store.save_summary(run_id, language, markdown)