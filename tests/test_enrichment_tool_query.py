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


def test_repeated_empty_query_plan_reports_validation_cause():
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
    responses = iter([invalid_plan, invalid_plan])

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

    result = asyncio.run(enricher.enrich_batch([item]))

    failure = result.failures[item.id]
    assert failure.startswith("ValueError: Invalid enrichment tool plan:")
    assert "tool_requests.0" in failure
    assert "arguments.query" in failure
    assert "input_value" not in failure
