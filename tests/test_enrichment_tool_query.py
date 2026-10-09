import asyncio
import json
from datetime import datetime, timezone
from pathlib import Path
from types import SimpleNamespace

import pytest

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


def _block(block_id: str, content: str, refs: list[str]):
    from src.models import ContentBlock

    return ContentBlock(
        id=block_id,
        type="section",
        title="T",
        content=content,
        source_refs=list(refs),
    )


def test_citation_to_an_empty_search_result_keeps_the_block(caplog):
    """A search that returned nothing must not cost the block it fed."""
    from src.processing.tools import ToolResult

    blocks = [_block("summary", "Body.", []), _block("background", "Ctx.", ["tool-1-1"])]
    results = [ToolResult("tool-1", "background", "web_search", [])]

    with caplog.at_level("WARNING", logger="src.ai.enricher"):
        ContentEnricher._validate_blocks(blocks, PROFILES.get("ai-industry"), results)

    assert [b.id for b in blocks] == ["summary", "background"]
    assert blocks[1].source_refs == []
    assert "search that returned nothing" in caplog.text


def test_citation_to_a_request_that_never_happened_still_fails():
    """A ref to a request Horizon never made is a real hallucination."""
    from src.processing.tools import ToolResult

    blocks = [_block("summary", "Body.", []), _block("background", "Ctx.", ["tool-9-1"])]
    results = [ToolResult("tool-1", "background", "web_search", [])]

    with pytest.raises(ValueError, match="unknown source refs"):
        ContentEnricher._validate_blocks(blocks, PROFILES.get("ai-industry"), results)


def test_citation_to_a_real_result_is_preserved():
    from src.processing.tools import ToolResult

    blocks = [_block("summary", "Body.", []), _block("background", "Ctx.", ["tool-1-1"])]
    results = [
        ToolResult(
            "tool-1",
            "background",
            "web_search",
            [{"title": "t", "url": "https://docs.example.com/x", "snippet": "s"}],
        )
    ]

    ContentEnricher._validate_blocks(blocks, PROFILES.get("ai-industry"), results)

    assert blocks[1].source_refs == ["tool-1-1"]
