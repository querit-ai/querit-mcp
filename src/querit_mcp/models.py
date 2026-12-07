"""Structured MCP output models."""

from __future__ import annotations

from pydantic import BaseModel, ConfigDict, Field


class HighlightsOptions(BaseModel):
    model_config = ConfigDict(extra="forbid")

    query: str | None = Field(default=None, min_length=1, max_length=2_000, description="Topic to highlight")
    max_characters: int | None = Field(default=None, ge=100, le=8_000, serialization_alias="maxCharacters")


class OutputModel(BaseModel):
    model_config = ConfigDict(extra="forbid")


class SearchResult(OutputModel):
    url: str | None = None
    page_age: str | None = None
    title: str | None = None
    snippet: str | None = None
    site_name: str | None = None
    site_icon: str | None = None
    sentences: list[str] | None = None
    sentences_truncated: bool = False
    highlights: list[str] | None = None


class SearchOutput(OutputModel):
    query: str
    search_id: str | None = None
    took: str | None = None
    results: list[SearchResult] = Field(default_factory=list)
    omitted_result_count: int = 0
    response_truncated: bool = False


class ContentsMetadata(OutputModel):
    title: str | None = None
    url: str | None = None
    publish_time: str | None = None
    site_name: str | None = None
    site_icon: str | None = None


class ContentsResult(OutputModel):
    id: str | None = None
    status: str | None = None
    url: str | None = None
    content: str | None = None
    metadata: ContentsMetadata | None = None
    content_truncated: bool = False
    highlights: list[str] | None = None


class ContentsStatus(OutputModel):
    id: str | None = None
    status: str


class ContentsOutput(OutputModel):
    search_id: str | None = None
    search_time: float | None = None
    results: list[ContentsResult] = Field(default_factory=list)
    statuses: list[ContentsStatus] = Field(default_factory=list)
    omitted_result_count: int = 0
    response_truncated: bool = False
