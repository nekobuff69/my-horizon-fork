"""Tests for cross-run suppression of already-published items."""

from __future__ import annotations

from datetime import date, datetime, timedelta, timezone
from pathlib import Path
from types import SimpleNamespace

from src.models import ContentItem, SourceType
from src.orchestrator import HorizonOrchestrator
from src.storage.manager import SEEN_RETENTION_DAYS, StorageManager


SINCE = datetime(2026, 10, 1, tzinfo=timezone.utc)


def make_item(item_id: str, url: str) -> ContentItem:
    return ContentItem(
        id=item_id,
        source_type=SourceType.RSS,
        title=item_id,
        url=url,
        published_at=SINCE,
    )


def make_orchestrator(tmp_path: Path) -> HorizonOrchestrator:
    orchestrator = HorizonOrchestrator.__new__(HorizonOrchestrator)
    orchestrator.storage = StorageManager(data_dir=str(tmp_path))
    return orchestrator


def test_first_run_keeps_every_item(tmp_path: Path) -> None:
    orchestrator = make_orchestrator(tmp_path)
    items = [make_item("a", "https://example.com/a"), make_item("b", "https://example.com/b")]

    assert orchestrator.filter_published(items) == items


def test_second_run_drops_items_published_by_the_first(tmp_path: Path) -> None:
    orchestrator = make_orchestrator(tmp_path)
    items = [make_item("a", "https://example.com/a"), make_item("b", "https://example.com/b")]
    orchestrator.record_published(items, "2026-10-01")

    fresh = [make_item("c", "https://example.com/c")]
    remaining = orchestrator.filter_published(items + fresh)

    assert [item.id for item in remaining] == ["c"]


def test_dedup_ignores_tracking_parameters(tmp_path: Path) -> None:
    """The same article shared with a utm campaign must count as published."""
    orchestrator = make_orchestrator(tmp_path)
    orchestrator.record_published(
        [make_item("a", "https://example.com/post?utm_source=x")], "2026-10-01"
    )

    remaining = orchestrator.filter_published([make_item("a", "https://example.com/post")])

    assert remaining == []


def test_items_filtered_out_of_a_digest_stay_eligible(tmp_path: Path) -> None:
    """Only emitted items are recorded, so a low score can still surface later."""
    orchestrator = make_orchestrator(tmp_path)
    rejected = [make_item("low", "https://example.com/low")]
    orchestrator.record_published([], "2026-10-01")

    assert orchestrator.filter_published(rejected) == rejected


def test_records_survive_a_new_storage_instance(tmp_path: Path) -> None:
    make_orchestrator(tmp_path).record_published(
        [make_item("a", "https://example.com/a")], "2026-10-01"
    )

    reopened = make_orchestrator(tmp_path)

    assert reopened.filter_published([make_item("a", "https://example.com/a")]) == []


def test_entries_past_retention_are_dropped(tmp_path: Path) -> None:
    storage = StorageManager(data_dir=str(tmp_path))
    stale = (date.today() - timedelta(days=SEEN_RETENTION_DAYS + 1)).isoformat()
    recent = date.today().isoformat()

    storage.record_published(
        ["https://old.example.com|old", "https://new.example.com|new"], stale
    )
    storage.record_published(["https://newer.example.com"], recent)

    retained = storage.load_seen()
    assert not any("old.example.com" in key for key in retained)
    assert any("newer.example.com" in key for key in retained)


def test_corrupt_state_is_ignored_rather_than_fatal(tmp_path: Path) -> None:
    (tmp_path / "seen.json").write_text("{not json", encoding="utf-8")
    orchestrator = make_orchestrator(tmp_path)
    items = [make_item("a", "https://example.com/a")]

    assert orchestrator.filter_published(items) == items


def test_seen_state_is_not_a_dict(tmp_path: Path) -> None:
    (tmp_path / "seen.json").write_text('["a", "b"]', encoding="utf-8")
    orchestrator = make_orchestrator(tmp_path)
    items = [make_item("a", "https://example.com/a")]

    assert orchestrator.filter_published(items) == items