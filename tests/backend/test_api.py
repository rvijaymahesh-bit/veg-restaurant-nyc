import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "server"))

import pytest  # noqa: E402
from fastapi.testclient import TestClient  # noqa: E402

import agents  # noqa: E402
import mock_data  # noqa: E402
import tracing  # noqa: E402
from main import app  # noqa: E402

client = TestClient(app)


@pytest.fixture(autouse=True)
def sample_data(tmp_path, monkeypatch):
    """Run every test on the sample data, never touching a saved plan."""
    monkeypatch.setattr(mock_data, "GENERATED", tmp_path / "generated.json")
    monkeypatch.setattr(tracing, "TRACE_FILE", tmp_path / "trace.json")
    monkeypatch.setattr(tracing, "current", None)
    mock_data.data.clear()
    mock_data.data.update(mock_data.load_sample())


def finance(**params):
    response = client.get("/api/finance", params=params)
    assert response.status_code == 200
    return response.json()


def test_reference_endpoints():
    for path in ("brief", "market", "menu", "design", "marketing"):
        assert client.get(f"/api/{path}").status_code == 200


def test_menu_course_filter():
    dishes = client.get("/api/menu", params={"course": "main"}).json()
    assert dishes and all(d["course"] == "main" for d in dishes)


def test_year_filter_sums_to_total():
    total = finance()["summary"]["profit"]
    by_year = sum(finance(year=y)["summary"]["profit"] for y in (2028, 2029, 2030))
    assert abs(total - by_year) < 0.01
    assert len(finance(year=2029)["months"]) == 12


def test_scenarios_are_ordered():
    low, base, high = (finance(scenario=s)["summary"]["profit"] for s in ("low", "base", "high"))
    assert low < base < high


def test_breakeven_covers_give_zero_profit():
    """Scaling a mature month to the break-even covers leaves no profit."""
    data = finance()
    month = data["months"][-1]
    nights = data["summary"]["nights_per_month"]
    a = mock_data.data["brief"]["assumptions"]
    fixed = a["labor_fixed"] + a["other_fixed"] + 150 * mock_data.data["brief"]["sqft"] / 12
    variable = (month["costs"] - fixed) / month["covers"]
    covers = data["summary"]["breakeven_covers"] * nights
    assert abs(covers * (data["summary"]["avg_spend"] - variable) - fixed) < fixed * 0.01


def test_generate_replaces_the_plan(monkeypatch):
    plan = mock_data.load_sample()
    plan["brief"]["name"] = "Test Kitchen"
    monkeypatch.setattr(agents, "generate_plan", lambda idea, **hooks: plan)
    response = client.post("/api/generate", json={"idea": "A small vegetarian counter"})
    assert response.status_code == 200 and response.json()["name"] == "Test Kitchen"
    assert client.post("/api/reset").json()["name"] == "Marigold & Root"


def test_generate_rejects_short_idea_and_foreign_host():
    assert client.post("/api/generate", json={"idea": "x"}).status_code == 422
    assert client.get("/api/brief", headers={"host": "evil.example"}).status_code == 400


def test_bad_inputs():
    assert client.get("/api/finance", params={"neighborhood": "x"}).status_code == 404
    assert client.get("/api/finance", params={"year": 2040}).status_code == 422
    assert client.get("/api/finance", params={"scenario": "x"}).status_code == 422


def test_poster_text_color_is_always_legible():
    assert agents.readable("#4a2f28", "#f6f0e3") == "#f6f0e3"  # already legible: unchanged
    for bg in ("#000000", "#777777", "#e0a12b", "#8a9a5b", "#ffffff"):
        assert agents.contrast(bg, agents.readable(bg, bg)) >= 4.5


def test_what_if_sliders_move_profit():
    base = finance()["summary"]["profit"]
    assert finance(price_change=10)["summary"]["profit"] > base
    assert finance(guest_change=-10)["summary"]["profit"] < base
    assert client.get("/api/finance", params={"price_change": 99}).status_code == 422


def test_trace_records_each_agent(monkeypatch):
    def fake(idea, on_call, on_start):
        on_start("Marketing lead", "context sent")
        return mock_data.load_sample()

    assert client.get("/api/trace").json()["status"] == "none"
    monkeypatch.setattr(agents, "generate_plan", fake)
    client.post("/api/generate", json={"idea": "A small vegetarian counter"})
    trace = client.get("/api/trace").json()
    assert trace["status"] == "done" and len(trace["spans"]) == 5
    marketing = trace["spans"][-1]
    assert marketing["input"] == "context sent" and marketing["status"] == "failed"  # started, never answered
