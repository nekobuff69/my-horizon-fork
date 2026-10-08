from __future__ import annotations

import asyncio
from datetime import datetime, timedelta, timezone
from unittest.mock import AsyncMock, MagicMock

import httpx
from src.models import RSSSourceConfig
from src.scrapers.rss import RSSScraper

_FEED = """<?xml version="1.0" encoding="UTF-8" ?>
<rss version="2.0"><channel><title>Test</title>
  <item>
    <guid>entry-1</guid>
    <title>Item 1</title>
    <link>https://example.com/item-1</link>
    <pubDate>Fri, 24 Apr 2026 12:00:00 GMT</pubDate>
    <description>Short summary from feed.</description>
  </item>
</channel></rss>
"""
_SINCE = datetime(2026, 4, 24, 0, 0, tzinfo=timezone.utc)


def _make_feed_client(feed_text: str) -> AsyncMock:
    response = MagicMock()
    response.text = feed_text
    response.raise_for_status.return_value = None
    client = AsyncMock()
    client.get.return_value = response
    return client


def test_rss_ids_are_deterministic() -> None:
    client = _make_feed_client(_FEED)
    source = RSSSourceConfig(
        name="Test", url="https://example.com/feed.xml", profile="rss-profile"
    )
    scraper = RSSScraper([source], client)

    first_item = asyncio.run(scraper.fetch(_SINCE))[0]
    first = first_item.id
    second = asyncio.run(scraper.fetch(_SINCE))[0].id

    assert first == second
    assert first == "rss:example.com_feed.xml:5e2d5d1e58e94d76"
    assert first_item.profile == "rss-profile"


def test_timezone_less_pubdate_is_treated_as_utc() -> None:
    client = _make_feed_client(_FEED.replace(" GMT", ""))
    source = RSSSourceConfig(name="Test", url="https://example.com/feed.xml")
    scraper = RSSScraper([source], client)

    items = asyncio.run(scraper.fetch(_SINCE))

    assert len(items) == 1
    assert items[0].published_at == datetime(
        2026, 4, 24, 12, 0, tzinfo=timezone.utc
    )


def _make_registry(name: str, extractor):
    registry = MagicMock()
    registry.get.side_effect = lambda n: extractor if n == name else None
    return registry


def test_content_extractor_replaces_feed_content() -> None:
    client = _make_feed_client(_FEED)
    extractor = AsyncMock()
    extractor.extract.return_value = "Full article text from extractor."

    source = RSSSourceConfig(
        name="Test", url="https://example.com/feed.xml", content_extractor="my-ext"
    )
    scraper = RSSScraper([source], client, extractors=_make_registry("my-ext", extractor))
    items = asyncio.run(scraper.fetch(_SINCE))

    assert len(items) == 1
    assert items[0].content == "Full article text from extractor."
    extractor.extract.assert_awaited_once_with("https://example.com/item-1", client)


def test_content_extractor_falls_back_on_none() -> None:
    client = _make_feed_client(_FEED)
    extractor = AsyncMock()
    extractor.extract.return_value = None  # extraction failed

    source = RSSSourceConfig(
        name="Test", url="https://example.com/feed.xml", content_extractor="my-ext"
    )
    scraper = RSSScraper([source], client, extractors=_make_registry("my-ext", extractor))
    items = asyncio.run(scraper.fetch(_SINCE))

    assert len(items) == 1
    assert items[0].content == "Short summary from feed."


def test_unknown_extractor_name_ignored() -> None:
    client = _make_feed_client(_FEED)
    source = RSSSourceConfig(
        name="Test", url="https://example.com/feed.xml", content_extractor="nonexistent"
    )
    scraper = RSSScraper([source], client, extractors=_make_registry("other", AsyncMock()))
    items = asyncio.run(scraper.fetch(_SINCE))

    assert len(items) == 1
    assert items[0].content == "Short summary from feed."


def test_http_error_without_message_still_names_the_failure(caplog) -> None:
    """Network errors that stringify to '' must still identify themselves in logs."""
    client = AsyncMock()
    client.get.side_effect = httpx.ConnectError("")
    source = RSSSourceConfig(name="Broken Feed", url="https://example.com/feed.xml")
    scraper = RSSScraper([source], client)

    with caplog.at_level("WARNING", logger="src.scrapers.rss"):
        items = asyncio.run(scraper.fetch(_SINCE))

    assert items == []
    assert "ConnectError" in caplog.text
    assert "Broken Feed" in caplog.text


def test_http_error_with_message_keeps_status_text(caplog) -> None:
    """A 404 must surface the status text, not just the class name."""
    response = MagicMock()
    response.raise_for_status.side_effect = httpx.HTTPStatusError(
        "Client error '404 Not Found' for url 'https://example.com/feed.xml'",
        request=httpx.Request("GET", "https://example.com/feed.xml"),
        response=httpx.Response(404),
    )
    client = AsyncMock()
    client.get.return_value = response
    source = RSSSourceConfig(name="Gone Feed", url="https://example.com/feed.xml")
    scraper = RSSScraper([source], client)

    with caplog.at_level("WARNING", logger="src.scrapers.rss"):
        items = asyncio.run(scraper.fetch(_SINCE))

    assert items == []
    assert "Gone Feed" in caplog.text
    assert "404 Not Found" in caplog.text


def _feed_published(hours_ago: float) -> str:
    """Build a one-item feed dated relative to now."""
    published = datetime.now(timezone.utc) - timedelta(hours=hours_ago)
    return _FEED.replace(
        "Fri, 24 Apr 2026 12:00:00 GMT",
        published.strftime("%a, %d %b %Y %H:%M:%S GMT"),
    )


def test_source_window_hours_admits_items_older_than_the_global_window() -> None:
    """A slow feed must still contribute inside a daily run."""
    client = _make_feed_client(_feed_published(hours_ago=72))
    source = RSSSourceConfig(
        name="Weekly", url="https://example.com/feed.xml", window_hours=168
    )
    scraper = RSSScraper([source], client)

    items = asyncio.run(scraper.fetch(datetime.now(timezone.utc)))

    assert len(items) == 1


def test_global_window_still_excludes_old_items_without_an_override() -> None:
    client = _make_feed_client(_feed_published(hours_ago=72))
    source = RSSSourceConfig(name="Daily", url="https://example.com/feed.xml")
    scraper = RSSScraper([source], client)

    items = asyncio.run(scraper.fetch(datetime.now(timezone.utc)))

    assert items == []


def test_source_window_cannot_narrow_below_the_global_window() -> None:
    """A narrower window_hours must not drop items the global window keeps."""
    client = _make_feed_client(_feed_published(hours_ago=1))
    source = RSSSourceConfig(
        name="Pinned", url="https://example.com/feed.xml", window_hours=1
    )
    scraper = RSSScraper([source], client)

    items = asyncio.run(
        scraper.fetch(datetime.now(timezone.utc) - timedelta(hours=24))
    )

    assert len(items) == 1

