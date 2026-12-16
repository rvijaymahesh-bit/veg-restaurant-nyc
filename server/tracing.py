"""Record what each agent did in the latest generation, for the Agents page."""
import json
import time

from mock_data import DATA_DIR

TRACE_FILE = DATA_DIR / "trace.json"
# (agent, wave): agents in the same wave run at the same time.
PIPELINE = [("Market Analyst", 1), ("Executive Chef", 1), ("Financial Analyst", 2),
            ("Interior Designer", 3), ("Marketing", 3)]
ROLE_NAMES = {"Marketing lead": "Marketing"}


class Recorder:
    def __init__(self, idea: str):
        self.started = time.time()
        self.idea = idea
        self.status = "running"
        self.total = None
        self.spans = {name: {"agent": name, "wave": wave, "status": "waiting", "start": None, "end": None,
                             "input": "", "output": None, "model": "", "input_tokens": 0, "output_tokens": 0}
                      for name, wave in PIPELINE}

    def now(self) -> float:
        return round(time.time() - self.started, 2)

    def on_start(self, role: str, context: str) -> None:
        self.spans[ROLE_NAMES.get(role, role)].update(status="running", start=self.now(), input=context)

    def on_call(self, role: str, context: str, message) -> None:
        output = message.parsed_output.model_dump() if message.parsed_output else None
        self.spans[ROLE_NAMES.get(role, role)].update(
            status="done" if output else "failed", end=self.now(), output=output, model=message.model,
            input_tokens=message.usage.input_tokens, output_tokens=message.usage.output_tokens)

    def finish(self, ok: bool) -> None:
        self.total = self.now()
        self.status = "done" if ok else "failed"
        for span in self.spans.values():
            if span["status"] == "running":
                span.update(status="failed", end=self.total)
        TRACE_FILE.write_text(json.dumps(self.snapshot()), encoding="utf-8")

    def snapshot(self) -> dict:
        return {"idea": self.idea, "status": self.status,
                "total": self.total if self.total is not None else self.now(),
                "spans": list(self.spans.values())}


current: Recorder | None = None


def latest() -> dict:
    if current and current.status == "running":
        return current.snapshot()
    if TRACE_FILE.exists():
        return json.loads(TRACE_FILE.read_text(encoding="utf-8"))
    return {"idea": "", "status": "none", "total": 0, "spans": list(Recorder("").spans.values())}


def clear() -> None:
    global current
    current = None
    TRACE_FILE.unlink(missing_ok=True)
