---
layout: default
title: Scoring System
---

# Scoring System

A release announcement and an engineering deep dive earn their place for
different reasons. Horizon routes each item to one profile and scores it from
0 to 10 using that profile's rubric. You choose the threshold for each profile
in the runtime configuration.

## Pipeline

1. **Profile resolution** — An explicit source profile is used directly. A
   missing profile or `"auto"` is matched by AI using all loaded `match.md`
   prompts; a candidate array limits that choice to the listed profiles.
2. **Content preparation** — The profile's `content.analysis_max_chars` and
   `content.sampling` control how much article text reaches the model. Sampling
   keeps either the opening or excerpts from the beginning, middle, and end.
   Available comments and engagement metadata are added separately.
3. **Profile analysis** — The selected profile's `analysis.md` prompt evaluates
   the item and returns a score, reason, one-sentence summary, and tags.
4. **Validation and retry** — Responses are parsed as JSON. Failed AI calls are
   retried with exponential backoff. An invalid analysis response gets one repair
   attempt; if it still fails validation, the analysis is stored with a null score.
5. **Profile filtering** — If a runtime threshold is configured for the resolved
   profile, only items meeting it continue. Without a threshold, analyzed items
   continue without score filtering.
6. **Near-miss fill** — When `near_miss_floor` is configured for a profile and
   the digest is still below `digest.max_items`, rejected items at or above that
   floor fill the remaining capacity, highest score first. See
   [Near-Miss Fill](#near-miss-fill).
7. **Digest selection** — Topic deduplication runs within each profile. Optional
   category quotas and a final item cap select the items to enrich.

Analysis and enrichment concurrency are configured through
`ai.analysis_concurrency` and `ai.enrichment_concurrency`. Result order is
preserved during analysis.

## Profile Rubrics

Each profile defines its own rubric in `analysis.md`. The built-in `tech-news`
profile uses this scale:

| Score | Tier | Description |
| --- | --- | --- |
| 9-10 | Groundbreaking | Major breakthroughs, paradigm shifts, major versions, significant research, or industry-changing announcements |
| 7-8 | High value | Important developments, technical deep-dives, novel approaches, insightful analysis, or valuable tools |
| 5-6 | Interesting | Incremental improvements, useful tutorials, moderate community interest, or useful but non-urgent developments |
| 3-4 | Low priority | Routine updates, common knowledge, shallow treatment, or promotion-dominated content |
| 0-2 | Noise | Spam, off-topic material, trivial updates, or purely promotional content |

Its prompt considers technical depth, novelty, likely impact, source quality,
relevance, concrete evidence, and substantive community discussion. Other
profiles can define different criteria for different content forms.

## Filtering

Thresholds belong to the runtime configuration and are keyed by profile ID:

```json
{
  "processing": {
    "profile_settings": {
      "tech-news": {
        "threshold": 8.0
      }
    }
  }
}
```

`threshold` accepts values from 0 to 10. Items at or above the threshold
continue. To analyze content without dropping it by score, use `null` or omit
the profile's settings:

```json
{
  "processing": {
    "profile_settings": {
      "tech-news": {
        "threshold": null
      }
    }
  }
}
```

A threshold passed to an MCP operation overrides all configured profile
thresholds for that operation. Analysis still produces scores when filtering is
disabled; only score-based filtering is bypassed. Topic deduplication and digest
limits still apply when configured.

## Tuning A Threshold

Every run writes `scored_items.json` under
`<data-dir>/<runs.runs_dir>/<run_id>/`, containing all analyzed items with
their scores, including the ones the threshold rejected. Read it before
changing a threshold:

```bash
jq '[.[] | .processing.analysis.score] | group_by(.) | map({score: .[0], n: length})' \
  data/runs/<run_id>/scored_items.json
```

`meta.json` carries the same information as a `score_distribution` histogram
plus `filter_diagnostics`, which separates items rejected for scoring too low
from items that never received a score. A non-zero `unscored` count means the
model returned no usable analysis, not that the items were irrelevant; those
failures are logged with their reason in the run log.

If the distribution piles up at one value, the model is not using the scale
and no threshold placement will separate the tiers well. Lower the threshold
and let `digest.max_items` trim the digest instead: items are ranked by score,
so a wider candidate pool keeps the ranking meaningful.

## Near-Miss Fill

A threshold places a hard cut inside a score band the model only resolves
loosely: the same item can score 4 and 5 on different runs. `near_miss_floor`
removes the cliff without weakening what a profile admits outright:

```json
{
  "processing": {
    "profile_settings": {
      "ai-security": {
        "threshold": 4.5,
        "near_miss_floor": 4.0
      }
    }
  }
}
```

With this configuration an `ai-security` item scoring 5.0 or higher is selected
as usual, and an item scoring 4.0–4.9 is only used when the digest would
otherwise ship under `digest.max_items`. Properties worth relying on:

- **Ranked, never first-come.** Near-misses are sorted by score, so they cannot
  displace a threshold survivor or outrank a better near-miss.
- **Bounded by capacity.** Without `digest.max_items` there is no unused
  capacity to fill and the floor never applies.
- **Last resort only.** If threshold survivors already reach `max_items`, no
  near-miss is added.
- **Per profile.** One profile can fill and another can stay strict; leaving
  `near_miss_floor` unset keeps the old threshold-only behavior exactly.
- **Duplicates are filtered cheaply.** Topic deduplication runs before the fill,
  so an exact URL or title repeat of a selected item is skipped instead of being
  paid for with an extra AI dedup call.

`meta.json` records what happened: `near_miss_count` is how many near-misses
reached the digest, and `filter_diagnostics.near_miss_admitted` plus
`filter_diagnostics.near_miss_titles` name them. Rejected items that were not
admitted stay in `below_threshold`.

## When Analysis Fails Entirely

If no item receives a score, Horizon stops before filtering and writes no
digest. That state means the model or endpoint is broken, not that the day was
quiet, and an empty digest is indistinguishable from a genuinely slow news day
once it reaches a reader. The run instead fails with an error naming the model,
and `meta.json` records:

```json
{
  "status": "analysis_failed",
  "analysis_failure": {
    "model": "example-model",
    "attempted": 56,
    "first_failure": "Analysis failed: BadRequestError..."
  }
}
```

A *partial* failure is not fatal: if at least one item scored, the digest is
still published and `filter_diagnostics.unscored` reports the rest. Check that
count when a digest looks thinner than expected.

Collection and balanced digest settings remain in the runtime configuration:

```json
{
  "collection": {
    "time_window_hours": 24
  },
  "digest": {
    "max_items": 20,
    "category_groups": {
      "ai": {
        "limit": 5,
        "categories": ["ai-news", "ai-tools", "machine-learning"]
      }
    },
    "default_group": "other",
    "default_group_limit": 3
  }
}
```

`collection.time_window_hours` controls the fetch window. `category_groups`
limits each configured category group independently, and `max_items` caps the
merged result. These digest limits run after per-profile filtering and topic
deduplication, but before enrichment.

## Enrichment And Output

Selected items are enriched according to the profile's `enrichment.md` prompt
and block contract. A block can call a tool only when that tool is declared in
the block's `tools` list. The only built-in tool is `web_search`.

For every configured language, Horizon produces a localized title, section
blocks, and references when tool sources are cited. The renderer groups these
artifacts by profile and builds the Markdown briefing without a final AI call.
See [Processing Profiles](profiles.md) for the complete schema and output behavior.
