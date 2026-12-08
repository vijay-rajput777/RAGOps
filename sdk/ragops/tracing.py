"""Public tracing API: ``RunTrace`` context manager and ``trace`` decorator."""

from __future__ import annotations

import functools
import inspect
import time
from contextvars import ContextVar
from typing import Any, Callable, Iterable, Optional, Union

from .models import RAGRun, RetrievedChunk

# Exporters receive each finished RAGRun. Replaced later by an HTTP client.
_exporters: list[Callable[[RAGRun], None]] = []
_current: ContextVar[Optional["RunTrace"]] = ContextVar("ragops_current", default=None)


def add_exporter(fn: Callable[[RAGRun], None]) -> None:
    """Register a callable that receives every finished run."""
    _exporters.append(fn)


def clear_exporters() -> None:
    _exporters.clear()


def current_trace() -> Optional["RunTrace"]:
    """Return the active trace, or None outside a traced block."""
    return _current.get()


class RunTrace:
    """Context manager that records one RAG run and measures latency."""

    def __init__(self, project: str, **metadata: Any) -> None:
        self.run = RAGRun(project=project, metadata=dict(metadata))
        self._start = 0.0
        self._token = None

    # -- recording helpers -------------------------------------------------
    def log_query(self, query: str) -> None:
        self.run.query = query

    def log_chunks(self, chunks: Iterable[Union[RetrievedChunk, dict, str]]) -> None:
        for c in chunks:
            if isinstance(c, RetrievedChunk):
                self.run.chunks.append(c)
            elif isinstance(c, dict):
                self.run.chunks.append(RetrievedChunk(**c))
            else:
                self.run.chunks.append(RetrievedChunk(content=str(c)))

    def log_prompt(self, prompt: str) -> None:
        self.run.prompt = prompt

    def log_response(self, response: str) -> None:
        self.run.response = response

    # -- context manager ---------------------------------------------------
    def __enter__(self) -> "RunTrace":
        self._token = _current.set(self)
        self._start = time.perf_counter()
        return self

    def __exit__(self, exc_type, exc, tb) -> bool:
        self.run.latency_ms = (time.perf_counter() - self._start) * 1000
        if exc is not None:
            self.run.error = f"{exc_type.__name__}: {exc}"
        _current.reset(self._token)
        for export in list(_exporters):
            export(self.run)
        return False  # never swallow exceptions


def trace(project: str, **metadata: Any) -> Callable:
    """Decorator that traces a RAG function.

    The first positional argument (or ``query=``) is recorded as the query and
    a string return value is recorded as the response. Use
    ``current_trace()`` inside the function to log chunks and the prompt.
    """

    def decorator(fn: Callable) -> Callable:
        sig = inspect.signature(fn)

        @functools.wraps(fn)
        def wrapper(*args: Any, **kwargs: Any) -> Any:
            with RunTrace(project, **metadata) as t:
                bound = sig.bind_partial(*args, **kwargs)
                query = bound.arguments.get("query")
                if query is None and bound.arguments:
                    query = next(iter(bound.arguments.values()))
                if isinstance(query, str):
                    t.log_query(query)
                result = fn(*args, **kwargs)
                if isinstance(result, str):
                    t.log_response(result)
                return result

        return wrapper

    return decorator
