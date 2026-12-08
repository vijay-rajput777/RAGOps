import pytest

from ragops import (
    RetrievedChunk,
    RunTrace,
    add_exporter,
    clear_exporters,
    current_trace,
    trace,
)


@pytest.fixture(autouse=True)
def _reset():
    clear_exporters()
    yield
    clear_exporters()


def test_decorator_captures_full_run():
    runs = []
    add_exporter(runs.append)

    @trace(project="demo", env="test")
    def answer(query: str) -> str:
        t = current_trace()
        t.log_chunks([RetrievedChunk(content="c1", score=0.9), "c2"])
        t.log_prompt(f"Context: c1 c2\nQ: {query}")
        return "the answer"

    assert answer("what?") == "the answer"
    (run,) = runs
    assert run.project == "demo"
    assert run.query == "what?"
    assert [c.content for c in run.chunks] == ["c1", "c2"]
    assert run.prompt.endswith("Q: what?")
    assert run.response == "the answer"
    assert run.latency_ms >= 0
    assert run.metadata == {"env": "test"}
    assert run.to_dict()["run_id"] == run.run_id


def test_exception_is_recorded_and_propagates():
    runs = []
    add_exporter(runs.append)

    with pytest.raises(ValueError):
        with RunTrace("demo") as t:
            t.log_query("q")
            raise ValueError("boom")

    assert runs[0].error == "ValueError: boom"
    assert current_trace() is None
