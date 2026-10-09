"""Tests for the total-analysis-failure guard."""

from __future__ import annotations

from datetime import datetime, timezone
from pathlib import Path

import pytest

from src.models import (
    ClassificationResult,
    ContentAnalysis,
    ContentItem,
    ProcessingResult,
    SourceType,
)
from src.orchestrator import HorizonOrchestrator
from src.run_recorder import RunRecorder


SINCE = datetime(2026, 10, 9, tzinfo=timezone.utc)


def make_item(item_id: str, score: float | None, reason: str = "test") -> ContentItem:
    return ContentItem(
        id=item_id,
        source_type=SourceType.RSS,
        title=f"Item {item_id}",
        url=f"https://example.com/{item_id}",
        published_at=SINCE,
        processing=ProcessingResult(
            classification=ClassificationResult(
                profile="ai-industry", method="source_override"
            ),
            analysis=ContentAnalysis(score=score, reason=reason, summary=item_id),
        ),
    )


def make_orchestrator(tmp_path: Path) -> HorizonOrchestrator:
    orchestrator = HorizonOrchestrator.__new__(HorizonOrchestrator)
    orchestrator.config = type("Cfg", (), {"ai": type("A", (), {"model": "dead-model"})()})()
    orchestrator.run_recorder = RunRecorder(tmp_path / "runs")
    orchestrator.run_recorder.start({"entrypoint": "cli"})
    return orchestrator


def test_all_items_unscored_aborts_the_run(tmp_path: Path) -> None:
    orchestrator = make_orchestrator(tmp_path)
    items = [
        make_item("a", None, "Analysis failed: BadRequestError"),
        make_item("b", None, "Analysis failed: BadRequestError"),
    ]

    with pytest.raises(RuntimeError, match="All 2 items failed analysis"):
        orchestrator.raise_on_analysis_failure(items)

    meta = orchestrator.run_recorder._store.load_meta(orchestrator.run_recorder.run_id)
    assert meta["status"] == "analysis_failed"
    assert meta["analysis_failure"]["model"] == "dead-model"
    assert meta["analysis_failure"]["attempted"] == 2
    assert "BadRequestError" in meta["analysis_failure"]["first_failure"]


def test_partial_failure_is_tolerated(tmp_path: Path) -> None:
    """A few broken items must not discard a usable digest."""
    orchestrator = make_orchestrator(tmp_path)
    items = [make_item("a", 8.0), make_item("b", None, "Analysis failed")]

    orchestrator.raise_on_analysis_failure(items)


def test_all_items_scored_is_tolerated(tmp_path: Path) -> None:
    orchestrator = make_orchestrator(tmp_path)

    orchestrator.raise_on_analysis_failure([make_item("a", 8.0), make_item("b", 6.0)])


def test_empty_input_is_tolerated(tmp_path: Path) -> None:
    orchestrator = make_orchestrator(tmp_path)

    orchestrator.raise_on_analysis_failure([])


def test_missing_analysis_records_a_generic_failure(tmp_path: Path) -> None:
    orchestrator = make_orchestrator(tmp_path)
    items = [
        ContentItem(
            id="a",
            source_type=SourceType.RSS,
            title="Item a",
            url="https://example.com/a",
            published_at=SINCE,
            processing=ProcessingResult(
                classification=ClassificationResult(
                    profile="ai-industry", method="source_override"
                ),
                analysis=None,
            ),
        )
    ]

    with pytest.raises(RuntimeError, match="no analysis recorded"):
        orchestrator.raise_on_analysis_failure(items)