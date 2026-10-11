"""Built-in tools available to enrichment blocks."""

import asyncio
from dataclasses import dataclass
import logging
from pathlib import Path
from typing import Any

from ddgs.ddgs import DDGS  # real class; `from ddgs import DDGS` is a lazy proxy that breaks subclassing

from ..models import ContentItem
from .history import HistorySearchTool

logger = logging.getLogger(__name__)

# Pin web-search browser impersonation to Chrome on Windows. The stock ddgs
# HttpClient randomly picks a target (including safari_*), which intermittently
# fails with safari-related errors.
try:
    import primp
    from ddgs.http_client import HttpClient

    class _PinnedHttpClient(HttpClient):
        """HttpClient with browser impersonation pinned to Chrome on Windows."""

        def __init__(self, proxy: str | None = None, timeout: int | None = None, *, verify: bool | str = True) -> None:
            self.client = primp.Client(
                proxy=proxy,
                timeout=timeout,
                impersonate="chrome_144",
                impersonate_os="windows",
                verify=verify if isinstance(verify, bool) else True,
                ca_cert_file=verify if isinstance(verify, str) else None,
            )

    class _PinnedDDGS(DDGS):
        """DDGS whose search engines all use the pinned Chrome/Windows client."""

        def _get_engines(self, category: str, backend: str):
            engines = super()._get_engines(category, backend)
            for engine in engines:
                engine.http_client = _PinnedHttpClient(
                    proxy=self._proxy, timeout=self._timeout, verify=self._verify
                )
            return engines

    _search_client = _PinnedDDGS
except ImportError:
    _search_client = DDGS

# ddgs defaults to 5s, which is not enough for an engine that has to round-trip
# through a proxy. A timed-out search returns no results, so the enrichment
# block is written without external context.
SEARCH_TIMEOUT_SECONDS = 20


@dataclass(frozen=True)
class ToolResult:
    request_id: str
    block_id: str
    tool: str
    results: list[dict[str, str]]


class WebSearchTool:
    name = "web_search"

    async def execute(self, arguments: dict[str, Any]) -> list[dict[str, str]]:
        query = arguments.get("query")
        if not isinstance(query, str) or not query.strip():
            raise ValueError("web_search requires a non-empty query")
        try:
            raw = await asyncio.to_thread(
                _search_client(timeout=SEARCH_TIMEOUT_SECONDS).text,
                query.strip(),
                max_results=3,
            )
        except Exception as exc:
            logger.warning("web_search failed for %r: %s", query, exc)
            return []
        return [
            {
                "title": str(result.get("title", "")),
                "url": str(result.get("href", "")),
                "text": str(result.get("body", "")),
            }
            for result in (raw or [])
            if result.get("href")
        ]


class ToolRegistry:
    """Small allowlisted registry for executable profile tools."""

    def __init__(self, summaries_dir: Path | None = None):
        self._tools = {
            WebSearchTool.name: WebSearchTool(),
            HistorySearchTool.name: HistorySearchTool(summaries_dir),
        }

    @property
    def names(self) -> set[str]:
        return set(self._tools)

    async def execute(
        self,
        request_id: str,
        block_id: str,
        tool: str,
        arguments: dict[str, Any],
        current_item: ContentItem | None = None,
    ) -> ToolResult:
        try:
            implementation = self._tools[tool]
        except KeyError as exc:
            raise ValueError(f"Unknown enrichment tool: {tool}") from exc
        if isinstance(implementation, HistorySearchTool) and current_item is not None:
            results = await implementation.execute(
                arguments,
                before=current_item.published_at.astimezone().date(),
                exclude_url=str(current_item.url),
            )
        else:
            results = await implementation.execute(arguments)
        return ToolResult(
            request_id=request_id,
            block_id=block_id,
            tool=tool,
            results=results,
        )
