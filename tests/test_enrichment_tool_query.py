import asyncio
import json
from datetime import datetime, timezone
from pathlib import Path
from types import SimpleNamespace

from src.ai.enricher import ContentEnricher
from src.models import (
    ClassificationResult,
    ContentAnalysis,
    ContentItem,
    ProcessingResult,
    SourceType,
)
from src.processing import ProfileRegistry
from src.processing.tools import ToolRegistry


PROFILES = ProfileRegistry.load(
    Path(__file__).resolve().parents[1] / "profiles", "ai-industry"
)


def test_empty_search_query_is_rejected_and_replanned():
    responses = iter(
        [
            json.dumps(
                {
                    "tool_requests": [
                        {
                            "block_id": "background",
                            "tool": "web_search",
                            "arguments": {"query": "  "},
                            "purpose": "Find context",
                        }
                    ]
                }
            ),
            json.dumps({"tool_requests": []}),
            json.dumps(
                {
                    "title": "Technical release",
                    "blocks": [
                        {
                            "id": "summary",
                            "type": "section",
                            "title": "Summary",
                            "content": "The source reports a technical release.",
                            "source_refs": [],
                        },
                        {
                            "id": "background",
                            "type": "section",
                            "title": "Background",
                            "content": "No additional context is needed.",
                            "source_refs": [],
                        },
                    ],
                }
            ),
        ]
    )
    requests = []

    async def complete(**kwargs):
        requests.append(kwargs)
        return next(responses)

    item = ContentItem(
        id="rss:test:item",
        source_type=SourceType.RSS,
        title="A technical release",
        url="https://example.com/item",
        content="A project released a new architecture.",
        published_at=datetime.now(timezone.utc),
        profile="ai-industry",
        processing=ProcessingResult(
            classification=ClassificationResult(
                profile="ai-industry", method="source_override"
            ),
            analysis=ContentAnalysis(
                score=8.5,
                reason="Important release",
                summary="A new architecture was released.",
                tags=["systems"],
            ),
        ),
    )
    enricher = ContentEnricher(
        SimpleNamespace(complete=complete), PROFILES, ["en"], tools=ToolRegistry()
    )

    asyncio.run(enricher._enrich_item(item))

    assert len(requests) == 3
    assert "Validation error" in requests[1]["user"]
    assert "query" in requests[1]["user"]
    assert item.processing.artifacts["en"].blocks[0].id == "summary"



def test_unrecoverable_tool_plan_still_enriches_the_item(caplog):
    """A malformed plan must cost tool results, not the whole item."""
    invalid_plan = json.dumps(
        {
            "tool_requests": [
                {
                    "block_id": "background",
                    "tool": "web_search",
                    "arguments": {"query": "  "},
                    "purpose": "Find context",
                }
            ]
        }
    )
    artifact = json.dumps(
        {
            "title": "Technical release",
            "blocks": [
                {
                    "id": "summary",
                    "type": "section",
                    "title": "Summary",
                    "content": "The source reports a technical release.",
                    "source_refs": [],
                },
                {
                    "id": "background",
                    "type": "section",
                    "title": "Background",
                    "content": "Written from the source content alone.",
                    "source_refs": [],
                },
            ],
        }
    )
    responses = iter([invalid_plan, invalid_plan, artifact])

    async def complete(**kwargs):
        return next(responses)

    item = ContentItem(
        id="rss:test:item",
        source_type=SourceType.RSS,
        title="A technical release",
        url="https://example.com/item",
        content="A project released a new architecture.",
        published_at=datetime.now(timezone.utc),
        profile="ai-industry",
        processing=ProcessingResult(
            classification=ClassificationResult(
                profile="ai-industry", method="source_override"
            ),
            analysis=ContentAnalysis(
                score=8.5,
                reason="Important release",
                summary="A new architecture was released.",
                tags=["systems"],
            ),
        ),
    )
    enricher = ContentEnricher(
        SimpleNamespace(complete=complete), PROFILES, ["en"], tools=ToolRegistry()
    )

    with caplog.at_level("WARNING", logger="src.ai.enricher"):
        result = asyncio.run(enricher.enrich_batch([item]))

    assert result.failed_ids == []
    assert item.id not in result.failures
    assert item.processing.artifacts["en"].blocks[0].id == "summary"
    assert "arguments.query" in caplog.text


def test_retry_samples_instead_of_repeating_the_greedy_attempt():
    """A greedy retry can reproduce the same malformed output."""
    responses = iter(
        [
            "not json at all",
            json.dumps({"tool_requests": []}),
            json.dumps(
                {
                    "title": "Technical release",
                    "blocks": [
                        {
                            "id": "summary",
                            "type": "section",
                            "title": "Summary",
                            "content": "The source reports a release.",
                            "source_refs": [],
                        },
                        {
                            "id": "background",
                            "type": "section",
                            "title": "Background",
                            "content": "Context written from source.",
                            "source_refs": [],
                        },
                    ],
                }
            ),
        ]
    )
    requests = []

    async def complete(**kwargs):
        requests.append(kwargs)
        return next(responses)

    item = ContentItem(
        id="rss:test:retry",
        source_type=SourceType.RSS,
        title="A technical release",
        url="https://example.com/retry",
        content="A project released a new architecture.",
        published_at=datetime.now(timezone.utc),
        profile="ai-industry",
        processing=ProcessingResult(
            classification=ClassificationResult(
                profile="ai-industry", method="source_override"
            ),
            analysis=ContentAnalysis(
                score=8.5,
                reason="Important release",
                summary="A new architecture was released.",
                tags=["systems"],
            ),
        ),
    )
    enricher = ContentEnricher(
        SimpleNamespace(complete=complete), PROFILES, ["en"], tools=ToolRegistry()
    )

    asyncio.run(enricher._enrich_item(item))

    assert requests[0]["temperature"] == 0
    assert requests[1]["temperature"] > 0
