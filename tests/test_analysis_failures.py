"""Regression tests for analysis failures and per-run score history."""

import json
import logging
from datetime import datetime, timezone
from pathlib import Path
from types import SimpleNamespace

import pytest

from src.ai.analyzer import ContentAnalyzer
from src.ai.utils import parse_json_response
from src.models import (
    ClassificationResult,
    ContentAnalysis,
    ContentItem,
    ProcessingResult,
    ProfileSettingsConfig,
    SourceType,
)
from src.orchestrator import HorizonOrchestrator
from src.processing.scores import format_score_distribution, score_distribution
from src.run_recorder import FilterDiagnostics, RunRecorder


def make_item(item_id: str, score: float, profile: str = "ai-industry") -> ContentItem:
    return ContentItem(
        id=item_id,
        source_type=SourceType.RSS,
        title=f"Item {item_id}",
        url=f"https://example.com/{item_id}",
        published_at=datetime(2026, 10, 8, tzinfo=timezone.utc),
        profile=profile,
        processing=ProcessingResult(
            classification=ClassificationResult(profile=profile, method="source_override"),
            analysis=ContentAnalysis(score=score, reason="test", summary=item_id),
        ),
    )


def unscored_item(item_id: str) -> ContentItem:
    return ContentItem(
        id=item_id,
        source_type=SourceType.RSS,
        title=f"Item {item_id}",
        url=f"https://example.com/{item_id}",
        published_at=datetime(2026, 10, 8, tzinfo=timezone.utc),
        profile="ai-industry",
        processing=ProcessingResult(
            classification=ClassificationResult(
                profile="ai-industry", method="source_override"
            ),
            analysis=ContentAnalysis(
                score=None, reason="Analysis response parse failed", summary=item_id
            ),
        ),
    )


def test_parse_json_response_rejects_missing_content() -> None:
    with pytest.raises(ValueError, match="model returned no content"):
        parse_json_response(None)  # type: ignore[arg-type]


def test_parse_json_response_rejects_blank_content() -> None:
    with pytest.raises(ValueError, match="empty response"):
        parse_json_response("   \n ")


def test_analysis_of_empty_response_is_reported_as_failure_not_bad_json() -> None:
    result, failure = ContentAnalyzer._validate_analysis_response(None)  # type: ignore[arg-type]

    assert result is None
    assert failure == "model returned no content"


def test_unscored_items_are_visible_in_the_score_distribution() -> None:
    items = [make_item("a", 9.0), make_item("b", 6.0), unscored_item("c")]

    buckets = score_distribution(items)

    assert buckets["unscored"] == 1
    assert buckets["9-10"] == 1
    assert buckets["5-6"] == 1
    assert "unscored=1" in format_score_distribution(buckets)


def test_run_records_scores_and_filter_reasons(tmp_path: Path) -> None:
    recorder = RunRecorder(tmp_path / "runs")
    recorder.start({"entrypoint": "cli", "thresholds": {"ai-industry": 5.0}})

    analyzed = [make_item("kept", 8.0), unscored_item("dropped-unscored"), make_item("low", 2.0)]
    buckets = recorder.record_scores(analyzed)

    recorder.record_filtering(
        FilterDiagnostics(
            below_threshold=1,
            unscored=1,
            rejected_titles=["Item dropped-unscored", "Item low"],
        ),
        items=[analyzed[0]],
        threshold_count=1,
        topic_dedup_count=1,
        topic_dedup_removed=0,
        selected_count=1,
    )

    run_id = recorder.run_id
    assert run_id is not None
    meta = recorder._store.load_meta(run_id)
    assert buckets["unscored"] == 1
    assert meta["score_distribution"]["unscored"] == 1
    assert meta["filter_diagnostics"]["unscored"] == 1
    assert meta["filter_diagnostics"]["below_threshold"] == 1
    # Rejected items must survive on disk, otherwise threshold tuning is blind.
    scored = recorder._store.load_items(run_id, "scored")
    assert [item["id"] for item in scored] == ["kept", "dropped-unscored", "low"]
    assert recorder._store.load_items(run_id, "filtered") == [
        json.loads(json.dumps(analyzed[0].model_dump(mode="json")))
    ]


def test_disabled_recorder_writes_nothing(tmp_path: Path) -> None:
    recorder = RunRecorder(tmp_path / "runs", enabled=False)

    assert recorder.start({"entrypoint": "cli"}) is None
    recorder.record_stage("raw", [make_item("a", 7.0)])
    recorder.record_scores([make_item("a", 7.0)])

    assert not (tmp_path / "runs").exists()


def test_unscored_rejection_is_logged_with_reason(
    caplog: pytest.LogCaptureFixture,
) -> None:
    orchestrator = HorizonOrchestrator.__new__(HorizonOrchestrator)
    orchestrator.config = SimpleNamespace(
        processing=SimpleNamespace(
            profile_settings={"ai-industry": ProfileSettingsConfig(threshold=5.0)}
        )
    )

    with caplog.at_level(logging.WARNING, logger="src.orchestrator"):
        diagnostics = orchestrator.collect_filter_diagnostics([unscored_item("x")])

    assert diagnostics.unscored == 1
    assert "Analysis response parse failed" in caplog.text