"""In-memory datasets: the sample JSON, or the last generated plan if one was saved."""
import json
from pathlib import Path

DATA_DIR = Path(__file__).parent / "data"
GENERATED = DATA_DIR / "generated.json"
SECTIONS = ("brief", "market", "menu", "design", "marketing")


def _load(name: str) -> dict:
    return json.loads((DATA_DIR / f"{name}.json").read_text(encoding="utf-8"))


def load_sample() -> dict:
    return {name: _load(name) for name in SECTIONS}


data = _load("generated") if GENERATED.exists() else load_sample()


def use_plan(plan: dict) -> None:
    GENERATED.write_text(json.dumps(plan, indent=2), encoding="utf-8")
    data.clear()
    data.update(plan)


def reset() -> None:
    GENERATED.unlink(missing_ok=True)
    data.clear()
    data.update(load_sample())
