import asyncio
from datetime import datetime, timezone
from pathlib import Path
from types import SimpleNamespace

import pytest
from pydantic import ValidationError
from rich.console import Console

from src.models import (
    AIConfig,
    CategoryGroupConfig,
    ClassificationResult,
    Config,
    ContentAnalysis,
    ContentItem,
    DigestConfig,
    ProcessingConfig,
    ProcessingResult,
    ProfileSettingsConfig,
    SourceType,
    SourcesConfig,
)
from src.orchestrator import HorizonOrchestrator
from src.processing import ProfileRegistry


def make_item(item_id: str, score: float, category: str | None) -> ContentItem:
    metadata = {"category": category} if category is not None else {}
    return ContentItem(
        id=item_id,
        source_type=SourceType.RSS,
        title=item_id,
        url=f"https://example.com/{item_id}",
        published_at=datetime.now(timezone.utc),
        metadata=metadata,
        profile="tech-news",
        processing=ProcessingResult(
            classification=ClassificationResult(
                profile="tech-news", method="source_override"
            ),
            analysis=ContentAnalysis(
                score=score, reason="test", summary=item_id
            ),
        ),
    )


def make_orchestrator(digest: DigestConfig) -> HorizonOrchestrator:
    orchestrator = HorizonOrchestrator.__new__(HorizonOrchestrator)
    orchestrator.config = SimpleNamespace(
        digest=digest,
        processing=ProcessingConfig(
            profile_settings={
                "tech-news": ProfileSettingsConfig(threshold=7.0),
                "tech-blog": ProfileSettingsConfig(
                    threshold=4.0, topic_dedup=False
                ),
                "finance-news": ProfileSettingsConfig(threshold=7.0),
            }
        ),
    )
    orchestrator.console = Console(record=True)
    return orchestrator


def test_unconfigured_balanced_digest_preserves_old_behavior() -> None:
    items = [make_item("lower", 7.0, "ai"), make_item("higher", 9.0, "finance")]
    result = make_orchestrator(DigestConfig()).apply_balanced_digest(items)

    assert result.enabled is False
    assert result.items is items


def test_category_groups_apply_limits_and_default_group_limit() -> None:
    filtering = DigestConfig(
        category_groups={
            "ai": CategoryGroupConfig(limit=2, categories=["ai", "ml"]),
            "finance": CategoryGroupConfig(limit=1, categories=["finance"]),
        },
        default_group_limit=1,
    )
    items = [
        make_item("ai-low", 7.0, "ai"),
        make_item("finance-low", 6.0, "finance"),
        make_item("other-high", 9.5, "world"),
        make_item("ai-high", 9.0, "ml"),
        make_item("finance-high", 8.5, "finance"),
        make_item("ai-mid", 8.0, "ai"),
        make_item("other-low", 5.0, None),
    ]

    result = make_orchestrator(filtering).apply_balanced_digest(items)

    assert [item.id for item in result.items] == [
        "other-high",
        "ai-high",
        "finance-high",
        "ai-mid",
    ]
    assert result.group_counts == {"other": 1, "ai": 2, "finance": 1}


def test_max_items_applies_after_group_limits() -> None:
    filtering = DigestConfig(
        max_items=2,
        category_groups={
            "ai": CategoryGroupConfig(limit=2, categories=["ai"]),
            "finance": CategoryGroupConfig(limit=2, categories=["finance"]),
        },
    )
    items = [
        make_item("finance", 8.0, "finance"),
        make_item("ai-top", 10.0, "ai"),
        make_item("ai-second", 9.0, "ai"),
    ]

    result = make_orchestrator(filtering).apply_balanced_digest(items)

    assert [item.id for item in result.items] == ["ai-top", "ai-second"]
    assert result.group_counts == {"ai": 2}


def test_max_items_works_without_category_groups() -> None:
    filtering = DigestConfig(max_items=1)
    items = [make_item("lower", 7.0, None), make_item("higher", 9.0, None)]

    result = make_orchestrator(filtering).apply_balanced_digest(items)

    assert [item.id for item in result.items] == ["higher"]


def test_filter_items_skips_ai_topic_dedup_for_disabled_profile(monkeypatch) -> None:
    orchestrator = make_orchestrator(DigestConfig())
    orchestrator.profiles = ProfileRegistry.load(
        Path(__file__).resolve().parents[1] / "profiles", "tech-news"
    )
    items = [make_item("first", 9.0, "blog"), make_item("second", 8.0, "blog")]
    for item in items:
        item.profile = "tech-blog"
        item.processing.classification.profile = "tech-blog"

    async def unexpected_dedup(input_items, *, log=True):  # type: ignore[no-untyped-def]
        raise AssertionError("AI topic dedup must be skipped for tech-blog")

    monkeypatch.setattr(orchestrator, "merge_topic_duplicates", unexpected_dedup)

    result = asyncio.run(
        orchestrator.filter_items(items, topic_dedup=True, apply_balance=False, log=False)
    )

    assert [item.id for item in result.items] == ["first", "second"]


def test_runtime_threshold_override_takes_priority() -> None:
    orchestrator = make_orchestrator(DigestConfig())
    item = make_item("item", 7.5, "ai")

    assert orchestrator.passes_profile_filter(item)
    assert not orchestrator.passes_profile_filter(item, threshold=8.0)


def test_profile_without_threshold_bypasses_score_filter() -> None:
    orchestrator = make_orchestrator(DigestConfig())
    orchestrator.config.processing.profile_settings = {}

    assert orchestrator.passes_profile_filter(make_item("item", 1.0, "ai"))


def test_rejects_settings_for_unknown_profile() -> None:
    config = Config(
        ai=AIConfig(
            provider="openai",
            model="test",
            api_key_env="TEST_API_KEY",
        ),
        sources=SourcesConfig(),
        processing=ProcessingConfig(
            profile_settings={
                "missing": ProfileSettingsConfig(threshold=7.0)
            }
        ),
    )

    with pytest.raises(ValueError, match="Unknown processing profile: missing"):
        HorizonOrchestrator(config, SimpleNamespace())


def test_appends_profiles_missing_from_configured_order() -> None:
    config = Config(
        ai=AIConfig(
            provider="openai",
            model="test",
            api_key_env="TEST_API_KEY",
        ),
        sources=SourcesConfig(),
        digest=DigestConfig(profile_order=["tech-news", "tech-blog"]),
    )

    HorizonOrchestrator(config, SimpleNamespace())

    assert config.digest.profile_order == [
        "tech-news",
        "tech-blog",
        "ai-creator",
        "finance-news",
    ]


def test_rejects_unknown_profile_order() -> None:
    profile_order = ["tech-news", "tech-blog", "finance-news", "missing"]
    config = Config(
        ai=AIConfig(
            provider="openai",
            model="test",
            api_key_env="TEST_API_KEY",
        ),
        sources=SourcesConfig(),
        digest=DigestConfig(profile_order=profile_order),
    )

    with pytest.raises(ValueError, match="contains unknown profiles.*missing"):
        HorizonOrchestrator(config, SimpleNamespace())


def test_duplicate_category_warns_and_first_group_wins() -> None:
    filtering = DigestConfig(
        category_groups={
            "first": CategoryGroupConfig(limit=1, categories=["shared"]),
            "second": CategoryGroupConfig(limit=2, categories=["shared"]),
        }
    )
    orchestrator = make_orchestrator(filtering)

    result = orchestrator.apply_balanced_digest(
        [make_item("top", 9.0, "shared"), make_item("second", 8.0, "shared")]
    )

    assert [item.id for item in result.items] == ["top"]
    assert result.duplicate_categories == ["shared"]
    assert "using 'first'" in orchestrator.console.export_text()


@pytest.mark.parametrize(
    "kwargs",
    [
        {"max_items": 0},
        {"default_group_limit": 0},
        {"category_groups": {"ai": {"limit": 0, "categories": ["ai"]}}},
        {"category_groups": {"ai": {"limit": 1, "categories": []}}},
        {"profile_order": ["tech-news", "tech-news"]},
        {"profile_order": ["tech-news", ""]},
    ],
)
def test_digest_config_rejects_invalid_values(kwargs) -> None:
    with pytest.raises(ValidationError):
        DigestConfig(**kwargs)


def test_run_applies_balanced_digest_before_enrichment(tmp_path, monkeypatch) -> None:
    config = Config(
        ai=AIConfig(
            provider="openai",
            model="test",
            api_key_env="TEST_API_KEY",
            languages=[],
        ),
        sources=SourcesConfig(),
        processing=ProcessingConfig(
            profile_settings={
                "tech-news": ProfileSettingsConfig(threshold=7.0)
            }
        ),
        digest=DigestConfig(
            max_items=1,
            category_groups={
                "ai": CategoryGroupConfig(limit=1, categories=["ai"]),
                "finance": CategoryGroupConfig(limit=1, categories=["finance"]),
            },
        ),
    )
    storage = SimpleNamespace()
    orchestrator = HorizonOrchestrator(config, storage)
    items = [
        make_item("ai", 9.0, "ai"),
        make_item("finance", 8.0, "finance"),
        make_item("below-threshold", 6.0, "ai"),
    ]
    enriched_ids: list[str] = []

    async def fetch_all_sources(since):  # type: ignore[no-untyped-def]
        return items

    async def analyze_content(input_items):  # type: ignore[no-untyped-def]
        return input_items

    async def merge_topic_duplicates(input_items, *, log=True):  # type: ignore[no-untyped-def]
        return input_items

    async def expand_twitter_discussion(input_items):  # type: ignore[no-untyped-def]
        return None

    async def enrich_important_items(input_items):  # type: ignore[no-untyped-def]
        enriched_ids.extend(item.id for item in input_items)

    monkeypatch.setattr(orchestrator, "fetch_all_sources", fetch_all_sources)
    monkeypatch.setattr(orchestrator, "analyze_items", analyze_content)
    monkeypatch.setattr(orchestrator, "merge_topic_duplicates", merge_topic_duplicates)
    monkeypatch.setattr(orchestrator, "_expand_twitter_discussion", expand_twitter_discussion)
    monkeypatch.setattr(orchestrator, "enrich_items", enrich_important_items)
    monkeypatch.chdir(tmp_path)

    asyncio.run(orchestrator.run())

    assert enriched_ids == ["ai"]


def test_run_balances_after_twitter_reanalysis(tmp_path, monkeypatch) -> None:
    config = Config(
        ai=AIConfig(
            provider="openai",
            model="test",
            api_key_env="TEST_API_KEY",
            languages=[],
        ),
        sources=SourcesConfig(),
        digest=DigestConfig(max_items=1),
    )
    orchestrator = HorizonOrchestrator(config, SimpleNamespace())
    items = [make_item("first", 9.0, "ai"), make_item("second", 8.0, "ai")]
    enriched_ids: list[str] = []

    async def fetch_all_sources(since):  # type: ignore[no-untyped-def]
        return items

    async def analyze_content(input_items):  # type: ignore[no-untyped-def]
        return input_items

    async def merge_topic_duplicates(input_items, *, log=True):  # type: ignore[no-untyped-def]
        return input_items

    async def expand_twitter_discussion(input_items):  # type: ignore[no-untyped-def]
        input_items[0].processing.analysis.score = 7.0
        input_items[1].processing.analysis.score = 10.0
        input_items.sort(
            key=lambda item: item.processing.analysis.score or 0,
            reverse=True,
        )

    async def enrich_important_items(input_items):  # type: ignore[no-untyped-def]
        enriched_ids.extend(item.id for item in input_items)

    monkeypatch.setattr(orchestrator, "fetch_all_sources", fetch_all_sources)
    monkeypatch.setattr(orchestrator, "analyze_items", analyze_content)
    monkeypatch.setattr(orchestrator, "merge_topic_duplicates", merge_topic_duplicates)
    monkeypatch.setattr(orchestrator, "_expand_twitter_discussion", expand_twitter_discussion)
    monkeypatch.setattr(orchestrator, "enrich_items", enrich_important_items)
    monkeypatch.chdir(tmp_path)

    asyncio.run(orchestrator.run())

    assert enriched_ids == ["second"]


def make_profile_item(
    item_id: str, score: float | None, profile: str = "tech-news"
) -> ContentItem:
    item = make_item(item_id, score if score is not None else 0.0, None)
    item.profile = profile
    item.processing.classification.profile = profile
    if score is None:
        item.processing.analysis = ContentAnalysis(
            score=None, reason="analysis produced no score", summary=item_id
        )
    return item


def make_fill_orchestrator(
    settings: dict[str, ProfileSettingsConfig], digest: DigestConfig
) -> HorizonOrchestrator:
    orchestrator = HorizonOrchestrator.__new__(HorizonOrchestrator)
    orchestrator.config = SimpleNamespace(
        digest=digest,
        processing=ProcessingConfig(profile_settings=settings),
    )
    orchestrator.console = Console(record=True)
    return orchestrator


def test_near_miss_fill_ranks_by_score_and_respects_floor() -> None:
    orchestrator = make_fill_orchestrator(
        {"tech-news": ProfileSettingsConfig(threshold=7.0, near_miss_floor=5.0)},
        DigestConfig(max_items=3),
    )
    survivor = make_profile_item("survivor", 9.0)
    pool = [
        survivor,
        make_profile_item("near-6.5", 6.5),
        make_profile_item("near-5.0", 5.0),
        make_profile_item("below-floor", 4.9),
        make_profile_item("noise", 1.0),
    ]

    fill = orchestrator.select_near_miss_items([survivor], pool)

    assert [item.id for item in fill] == ["near-6.5", "near-5.0"]


def test_near_miss_fill_needs_capacity_and_a_configured_floor() -> None:
    item = make_profile_item("near", 6.0)
    no_floor = make_fill_orchestrator(
        {"tech-news": ProfileSettingsConfig(threshold=7.0)},
        DigestConfig(max_items=3),
    )
    no_cap = make_fill_orchestrator(
        {"tech-news": ProfileSettingsConfig(threshold=7.0, near_miss_floor=5.0)},
        DigestConfig(),
    )
    full = make_fill_orchestrator(
        {"tech-news": ProfileSettingsConfig(threshold=7.0, near_miss_floor=5.0)},
        DigestConfig(max_items=1),
    )

    assert no_floor.select_near_miss_items([], [item]) == []
    assert no_cap.select_near_miss_items([], [item]) == []
    assert full.select_near_miss_items([make_profile_item("survivor", 9.0)], [item]) == []


def test_near_miss_fill_skips_unscored_and_selected_duplicates() -> None:
    orchestrator = make_fill_orchestrator(
        {"tech-news": ProfileSettingsConfig(threshold=7.0, near_miss_floor=5.0)},
        DigestConfig(max_items=5),
    )
    survivor = make_profile_item("survivor", 9.0)
    unscored = make_profile_item("unscored", None)
    same_url = make_profile_item("same-url", 6.0)
    same_url.url = survivor.url
    same_title = make_profile_item("same-title", 6.0)
    same_title.title = survivor.title
    distinct = make_profile_item("distinct", 6.0)

    fill = orchestrator.select_near_miss_items(
        [survivor], [survivor, unscored, same_url, same_title, distinct]
    )

    assert [item.id for item in fill] == ["distinct"]


def test_near_miss_fill_only_admits_items_that_reach_the_digest(monkeypatch) -> None:
    orchestrator = make_fill_orchestrator(
        {"tech-news": ProfileSettingsConfig(threshold=7.0, near_miss_floor=5.0)},
        DigestConfig(max_items=2),
    )
    items = [
        make_profile_item("survivor", 9.0),
        make_profile_item("near-6.0", 6.0),
        make_profile_item("near-5.5", 5.5),
    ]

    async def no_discussion_expansion(input_items):  # type: ignore[no-untyped-def]
        return None

    monkeypatch.setattr(orchestrator, "_expand_twitter_discussion", no_discussion_expansion)

    result = asyncio.run(
        orchestrator.select_digest_items(items, topic_dedup=False, log=False)
    )

    assert [item.id for item in result.items] == ["survivor", "near-6.0"]
    assert [item.id for item in result.near_miss_items] == ["near-6.0"]


def test_near_miss_fill_reports_nothing_when_balance_trims_it(monkeypatch) -> None:
    orchestrator = make_fill_orchestrator(
        {"tech-news": ProfileSettingsConfig(threshold=7.0, near_miss_floor=5.0)},
        DigestConfig(max_items=1),
    )
    items = [make_profile_item("survivor", 9.0), make_profile_item("near-6.0", 6.0)]

    async def no_discussion_expansion(input_items):  # type: ignore[no-untyped-def]
        return None

    monkeypatch.setattr(orchestrator, "_expand_twitter_discussion", no_discussion_expansion)

    result = asyncio.run(
        orchestrator.select_digest_items(items, topic_dedup=False, log=False)
    )

    assert [item.id for item in result.items] == ["survivor"]
    assert result.near_miss_items == []


def test_diagnostics_separate_near_miss_admissions_from_rejects() -> None:
    orchestrator = make_fill_orchestrator(
        {"tech-news": ProfileSettingsConfig(threshold=7.0, near_miss_floor=5.0)},
        DigestConfig(max_items=5),
    )
    admitted = make_profile_item("admitted", 6.0)
    rejected = make_profile_item("rejected", 4.0)
    survivor = make_profile_item("survivor", 9.0)

    diagnostics = orchestrator.collect_filter_diagnostics(
        [survivor, admitted, rejected], near_miss_ids=frozenset({"admitted"})
    )

    assert diagnostics.near_miss_admitted == 1
    assert diagnostics.near_miss_titles == ["admitted"]
    assert diagnostics.below_threshold == 1
    assert diagnostics.rejected_titles == ["rejected"]


def test_near_miss_floor_must_sit_below_threshold() -> None:
    with pytest.raises(ValidationError):
        ProfileSettingsConfig(threshold=5.0, near_miss_floor=5.0)

    assert ProfileSettingsConfig(threshold=5.0, near_miss_floor=4.0).near_miss_floor == 4.0
