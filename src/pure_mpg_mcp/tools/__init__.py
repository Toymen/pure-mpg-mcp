"""MCP tool registration: importing this package registers every `@mcp.tool()`.

Re-exports every tool function so the whole surface is reachable from one
place (`from pure_mpg_mcp.tools import *`, or via `pure_mpg_mcp.server`).
"""

from __future__ import annotations

from .authors import analyze_authors, coauthorship_analysis
from .collections_feeds import (
    get_collection,
    open_access_feed,
    organization_feed,
    recent_publications,
    search_collections,
    search_feed,
    service_info,
)
from .datasets import find_research_data, find_research_data_by_orcid
from .enrichment import enrich_publication, get_citation_metrics
from .export import export_publication, export_search_results, get_file_metadata
from .fulltext import find_full_text
from .lookup import author_publications, find_by_doi, list_languages, resolve_author
from .organizations import (
    get_organization,
    list_first_level_organizations,
    list_top_organizations,
    organization_children,
    organization_hierarchy,
    search_organizations,
)
from .search import get_publication, search_publications, search_raw
from .stats import publication_statistics

__all__ = [
    "analyze_authors",
    "author_publications",
    "coauthorship_analysis",
    "enrich_publication",
    "export_publication",
    "export_search_results",
    "find_by_doi",
    "find_full_text",
    "find_research_data",
    "find_research_data_by_orcid",
    "get_citation_metrics",
    "get_collection",
    "get_file_metadata",
    "get_organization",
    "get_publication",
    "list_first_level_organizations",
    "list_languages",
    "list_top_organizations",
    "open_access_feed",
    "organization_children",
    "organization_feed",
    "organization_hierarchy",
    "publication_statistics",
    "recent_publications",
    "resolve_author",
    "search_collections",
    "search_feed",
    "search_organizations",
    "search_publications",
    "search_raw",
    "service_info",
]
