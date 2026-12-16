"""FastAPI service for the restaurant launch planner. All figures are planning estimates."""
import logging
import threading
from typing import Literal, Optional

import anthropic
from fastapi import FastAPI, HTTPException, Query
from fastapi.middleware.cors import CORSMiddleware
from fastapi.middleware.trustedhost import TrustedHostMiddleware
from pydantic import BaseModel, Field, ValidationError

import agents
import mock_data
import tracing
from mock_data import data

app = FastAPI(title="Restaurant Launch Planner")
# Generating a plan spends API credit, so only this app on this machine may call the API.
app.add_middleware(CORSMiddleware, allow_origins=["http://localhost:3100", "http://127.0.0.1:3100"],
                   allow_methods=["GET", "POST"], allow_headers=["Content-Type"])
app.add_middleware(TrustedHostMiddleware, allowed_hosts=["localhost", "127.0.0.1", "testserver"])
generating = threading.Lock()

AGENTS = [
    {"name": "Market Analyst", "responsibility": "Research competition and customer segments", "route": "/market"},
    {"name": "Executive Chef", "responsibility": "Design menu and signature dishes", "route": "/menu"},
    {"name": "Interior Designer", "responsibility": "Create restaurant design concepts", "route": "/design"},
    {"name": "Financial Analyst", "responsibility": "Calculate food costs and break-even", "route": "/finance"},
    {"name": "Marketing", "responsibility": "Create branding and launch campaigns", "route": "/marketing"},
]

Scenario = Literal["low", "base", "high"]
Course = Literal["starter", "main", "dessert"]

# Estimated operating assumptions
PRICE_MULTIPLIER = {"low": 0.95, "base": 1.00, "high": 1.03}
RAMP_START = 0.60
RAMP_MONTHS = 12
FIRST_YEAR = 2028


class Dish(BaseModel):
    id: int
    name: str
    course: str
    price: float
    cost: float
    signature: bool
    icon: str
    description: str
    dietary: str
    food_cost_pct: float


class Month(BaseModel):
    month: str
    covers: int
    revenue: float
    costs: float
    profit: float
    cumulative: float


class Summary(BaseModel):
    neighborhood: str
    scenario: str
    year: Optional[int]
    startup_capital: float
    nights_per_month: int
    revenue: float
    costs: float
    profit: float
    margin_pct: float
    food_cost_pct: float
    avg_spend: float
    breakeven_covers: Optional[float]
    planned_covers: float
    payback_month: Optional[str]
    peak_cash_need: float


class Finance(BaseModel):
    summary: Summary
    months: list[Month]
    cost_breakdown: dict[str, float]


def find_neighborhood(nid: str) -> dict:
    for n in data["market"]["neighborhoods"]:
        if n["id"] == nid:
            return n
    raise HTTPException(404, f"Unknown neighborhood: {nid}")


def apply_filters(items: list[dict], course: Optional[str] = None) -> list[dict]:
    return [i for i in items if course is None or i["course"] == course]


def food_cost_pct() -> float:
    """Average food cost share across the a la carte menu."""
    return sum(d["cost"] for d in data["menu"]["dishes"]) / sum(d["price"] for d in data["menu"]["dishes"])


def a_la_carte_spend() -> float:
    """One average starter, main and dessert."""
    total = 0.0
    for course in ("starter", "main", "dessert"):
        dishes = apply_filters(data["menu"]["dishes"], course)
        total += sum(d["price"] for d in dishes) / len(dishes)
    return total


def build_finance(neighborhood: str, scenario: str, year: Optional[int],
                  price_change: float = 0, guest_change: float = 0) -> dict:
    """price_change and guest_change are what-if adjustments in percent."""
    brief, menu = data["brief"], data["menu"]
    a = brief["assumptions"]
    nights = a["nights_per_month"]
    hood = find_neighborhood(neighborhood)
    price = PRICE_MULTIPLIER[scenario] * (1 + price_change / 100)
    share = menu["tasting_share"]
    food_spend = (share * menu["tasting_price"] + (1 - share) * a_la_carte_spend()) * price
    bev_spend = menu["beverage_per_cover"] * price
    spend = food_spend + bev_spend
    food_pct = food_cost_pct()
    cogs_per_cover = food_spend * food_pct + bev_spend * menu["beverage_cost_pct"]
    rent = hood["rent_sqft_year"] * brief["sqft"] / 12
    mature_covers = brief["seats"] * a[f"turns_{scenario}"] * (1 + guest_change / 100)

    months, totals = [], []
    cumulative = -float(brief["startup_capital"])
    lowest, payback = cumulative, None
    for i in range(36):
        ramp = min(1.0, RAMP_START + (1 - RAMP_START) * i / (RAMP_MONTHS - 1))
        covers = mature_covers * ramp * nights
        revenue = covers * spend
        parts = {
            "Food and beverage": covers * cogs_per_cover,
            "Labor": a["labor_fixed"] + revenue * a["labor_variable_pct"],
            "Rent": rent,
            "Other operating": a["other_fixed"] + revenue * a["other_pct"],
        }
        costs = sum(parts.values())
        profit = revenue - costs
        cumulative += profit
        lowest = min(lowest, cumulative)
        label = f"{FIRST_YEAR + i // 12}-{i % 12 + 1:02d}"
        if payback is None and cumulative >= 0:
            payback = label
        months.append({"month": label, "covers": round(covers), "revenue": revenue,
                       "costs": costs, "profit": profit, "cumulative": cumulative})
        totals.append(parts)

    picked = [i for i, m in enumerate(months) if year is None or m["month"].startswith(str(year))]
    revenue = sum(months[i]["revenue"] for i in picked)
    costs = sum(months[i]["costs"] for i in picked)
    contribution = spend - cogs_per_cover - spend * (a["labor_variable_pct"] + a["other_pct"])
    fixed = a["labor_fixed"] + a["other_fixed"] + rent
    breakeven = fixed / contribution / nights if contribution > 0 else None
    return {
        "summary": {
            "neighborhood": hood["name"], "scenario": scenario, "year": year,
            "startup_capital": brief["startup_capital"], "nights_per_month": nights,
            "revenue": revenue, "costs": costs, "profit": revenue - costs,
            "margin_pct": (revenue - costs) / revenue * 100,
            "food_cost_pct": food_pct * 100, "avg_spend": spend,
            "breakeven_covers": breakeven, "planned_covers": mature_covers,
            "payback_month": payback, "peak_cash_need": -lowest,
        },
        "months": [months[i] for i in picked],
        "cost_breakdown": {k: sum(totals[i][k] for i in picked) for k in totals[0]},
    }


class Idea(BaseModel):
    idea: str = Field(min_length=10, max_length=1000)


@app.get("/api/brief")
def get_brief():
    return {**data["brief"], "agents": AGENTS}


@app.post("/api/generate")
def generate(body: Idea):
    """Run the five agents on a new idea and replace the current plan."""
    if not generating.acquire(blocking=False):
        raise HTTPException(409, "A plan is already being generated")
    recorder = tracing.current = tracing.Recorder(body.idea.strip())
    ok = False
    try:
        mock_data.use_plan(agents.generate_plan(body.idea.strip(), on_call=recorder.on_call, on_start=recorder.on_start))
        ok = True
    except anthropic.AuthenticationError:
        raise HTTPException(502, "Anthropic rejected the API key")
    except anthropic.APIStatusError as e:
        logging.exception("Claude API error")
        raise HTTPException(502, f"Claude API error {e.status_code}: {e.message}")
    except anthropic.APIConnectionError:
        raise HTTPException(502, "Could not reach the Claude API")
    except ValidationError:
        logging.exception("Invalid agent output")
        raise HTTPException(502, "An agent returned data in the wrong shape. Try again.")
    except RuntimeError as e:
        raise HTTPException(502, str(e))
    finally:
        recorder.finish(ok)
        generating.release()
    return get_brief()


@app.post("/api/reset")
def reset():
    mock_data.reset()
    tracing.clear()
    return get_brief()


@app.get("/api/trace")
def get_trace():
    return tracing.latest()


@app.get("/api/market")
def get_market():
    return data["market"]


@app.get("/api/menu", response_model=list[Dish])
def get_menu(course: Optional[Course] = None):
    return [{**d, "food_cost_pct": d["cost"] / d["price"] * 100}
            for d in apply_filters(data["menu"]["dishes"], course)]


@app.get("/api/menu/summary")
def get_menu_summary():
    return {"tasting_price": data["menu"]["tasting_price"]}


@app.get("/api/design")
def get_design():
    return data["design"]


@app.get("/api/marketing")
def get_marketing():
    return data["marketing"]


@app.get("/api/finance", response_model=Finance)
def get_finance(neighborhood: Optional[str] = None, scenario: Scenario = "base", year: Optional[int] = None,
                price_change: float = Query(0, ge=-30, le=30), guest_change: float = Query(0, ge=-40, le=40)):
    if year is not None and year not in range(FIRST_YEAR, FIRST_YEAR + 3):
        raise HTTPException(422, "year must be 2028, 2029 or 2030")
    return build_finance(neighborhood or data["market"]["neighborhoods"][0]["id"], scenario, year, price_change, guest_change)
