"""Data models describing a single RAG run."""

from __future__ import annotations

import uuid
from dataclasses import asdict, dataclass, field
from datetime import datetime, timezone
from typing import Any, Optional


def _now() -> datetime:
    return datetime.now(timezone.utc)


@dataclass
class RetrievedChunk:
    """One chunk returned by the retriever."""

    content: str
    source: Optional[str] = None
    score: Optional[float] = None
    metadata: dict[str, Any] = field(default_factory=dict)


@dataclass
class RAGRun:
    """A full record of one RAG invocation.

    Captures the query, retrieved chunks, final prompt, model response and
    latency so the run can be stored and evaluated later.
    """

    project: str
    query: Optional[str] = None
    chunks: list[RetrievedChunk] = field(default_factory=list)
    prompt: Optional[str] = None
    response: Optional[str] = None
    latency_ms: Optional[float] = None
    error: Optional[str] = None
    metadata: dict[str, Any] = field(default_factory=dict)
    run_id: str = field(default_factory=lambda: uuid.uuid4().hex)
    started_at: datetime = field(default_factory=_now)

    def to_dict(self) -> dict[str, Any]:
        data = asdict(self)
        data["started_at"] = self.started_at.isoformat()
        return data
