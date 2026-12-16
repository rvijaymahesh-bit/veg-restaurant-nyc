"""The five specialist agents, each one Claude call with a structured reply."""
import json
import os
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from typing import Annotated, Literal

import anthropic
from pydantic import BaseModel, Field

MODEL = "claude-opus-5-5"
OPENING = "Q1 2028"  # the finance model starts in January 2028
ENV_FILE = Path(__file__).parent / ".env"

Hex = Annotated[str, Field(pattern=r"^#[0-9a-fA-F]{6}$")]
Score = Annotated[int, Field(ge=1, le=5)]
Share = Annotated[float, Field(ge=0, le=1)]


class Neighborhood(BaseModel):
    id: str = Field(description="lowercase-hyphenated")
    name: str
    rent_sqft_year: float = Field(gt=0, description="USD per square foot per year")
    foot_traffic: Score
    fit: Score
    risk: str
    diners: str


class Competitor(BaseModel):
    type: str = Field(description="A category of competitor, not a named business")
    price: str
    gap: str


class Segment(BaseModel):
    name: str
    share: int = Field(ge=0, le=100)
    need: str


class Market(BaseModel):
    neighborhoods: list[Neighborhood] = Field(min_length=1, description="Four, best first")
    competitors: list[Competitor]
    segments: list[Segment] = Field(min_length=1, description="Shares add to 100")


class Dish(BaseModel):
    name: str
    price: float = Field(gt=0)
    cost: float = Field(gt=0, description="Ingredient cost per plate, USD")
    signature: bool
    icon: Literal["beet", "peach", "corn", "mushroom", "pasta", "eggplant", "cocoa", "pear"] = Field(
        description="Closest available illustration")
    description: str
    dietary: str = Field(description="Dietary labels and allergens")


class Menu(BaseModel):
    tasting_price: float = Field(gt=0)
    starters: list[Dish] = Field(min_length=1, description="Three")
    mains: list[Dish] = Field(min_length=1, description="Three")
    desserts: list[Dish] = Field(min_length=1, description="Two")


class Concept(BaseModel):
    id: str = Field(description="lowercase-hyphenated")
    name: str
    mood: str
    wall: Hex
    floor: Hex
    seat: Hex
    accent: Hex
    wood: Hex
    pattern: Literal["lattice", "arches", "slats"]
    materials: list[str]
    budget: str = Field(description="Fit-out estimate range, for example $650k-800k")


class Design(BaseModel):
    concepts: list[Concept] = Field(min_length=1, description="Three")


class Assumptions(BaseModel):
    seats: int = Field(gt=0, le=500)
    sqft: int = Field(gt=0, le=50_000)
    startup_capital: float = Field(gt=0)
    turns_low: float = Field(gt=0, le=5, description="Guests per seat per night")
    turns_base: float = Field(gt=0, le=5)
    turns_high: float = Field(gt=0, le=5)
    nights_per_month: int = Field(ge=1, le=31)
    tasting_share: Share = Field(description="Fraction of guests taking the tasting menu")
    beverage_per_cover: float = Field(ge=0)
    beverage_cost_pct: Share = Field(description="Fraction, not percent")
    labor_fixed: float = Field(ge=0, description="USD per month")
    labor_variable_pct: Share = Field(description="Fraction of revenue")
    other_fixed: float = Field(ge=0, description="USD per month")
    other_pct: Share = Field(description="Fraction of revenue")


class Swatch(BaseModel):
    name: str
    hex: Hex


class Campaign(BaseModel):
    phase: str
    timing: str
    activity: str
    budget: float = Field(ge=0)


class Poster(BaseModel):
    headline: str = Field(description="At most 24 characters")
    sub: str = Field(description="At most 45 characters")
    bg: Hex
    fg: Hex
    art: Literal["marigold", "leaf", "beet"]


class Marketing(BaseModel):
    name: str = Field(description="Original restaurant name, at most 20 characters")
    tagline: str
    voice: str
    names: list[str]
    palette: list[Swatch]
    campaigns: list[Campaign]
    posters: list[Poster] = Field(min_length=1, description="Three")


def contrast(a: str, b: str) -> float:
    """WCAG contrast ratio between two #rrggbb colors."""
    def luminance(color):
        channels = (int(color[i:i + 2], 16) / 255 for i in (1, 3, 5))
        r, g, b = (c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4 for c in channels)
        return 0.2126 * r + 0.7152 * g + 0.0722 * b
    low, high = sorted((luminance(a), luminance(b)))
    return (high + 0.05) / (low + 0.05)


def readable(bg: str, fg: str) -> str:
    """Keep the chosen text color if it is legible on bg, else use black or white."""
    if contrast(bg, fg) >= 4.5:
        return fg
    return max("#000000", "#ffffff", key=lambda color: contrast(bg, color))


def client() -> anthropic.Anthropic:
    key = os.environ.get("ANTHROPIC_API_KEY")
    if not key and ENV_FILE.exists():
        for line in ENV_FILE.read_text(encoding="utf-8").splitlines():
            name, _, value = line.partition("=")
            if name.strip() == "ANTHROPIC_API_KEY":
                key = value.strip()
    if not key:
        raise RuntimeError("ANTHROPIC_API_KEY is not set (server/.env)")
    # The host is fixed so the key is only ever sent to Anthropic.
    return anthropic.Anthropic(api_key=key, base_url="https://api.anthropic.com")


def run_agent(api: anthropic.Anthropic, role: str, task: str, context: str, schema: type[BaseModel], on_call=None, on_start=None):
    if on_start:
        on_start(role, context)
    with api.beta.messages.stream(
        model=MODEL,
        max_tokens=16000,
        output_config={"effort": "medium"},
        output_format=schema,
        betas=["server-side-fallback-2026-07-01"],
        fallbacks="default",
        system=(f"You are the {role} planning a restaurant launch. {task} Figures are your planning "
                "estimates from general knowledge, so be realistic and conservative. Do not use the "
                "names of real businesses. Keep text short."),
        messages=[{"role": "user", "content": context}],
    ) as stream:
        message = stream.get_final_message()
    if on_call:
        on_call(role, context, message)
    if message.stop_reason != "end_turn" or message.parsed_output is None:
        raise RuntimeError(f"{role} did not finish (stop reason: {message.stop_reason})")
    return message.parsed_output


def generate_plan(idea: str, on_call=None, on_start=None) -> dict:
    """Run all five agents. `on_call(role, context, message)` observes each reply (used by the evals)."""
    api = client()
    brief = f"Restaurant idea: {idea}\nTarget opening: {OPENING}"
    with ThreadPoolExecutor(max_workers=3) as pool:
        # Wave 1
        market_job = pool.submit(run_agent, api, "Market Analyst", "Research competition and customer segments.", brief, Market, on_call, on_start)
        menu_job = pool.submit(run_agent, api, "Executive Chef", "Design the menu and signature dishes. In a vegetarian or vegan kitchen no ingredient may come from slaughter: whenever a dish uses cheese, name it as vegetarian-rennet (or vegan) cheese in the description, and use no cheese that is only made with animal rennet.", brief, Menu, on_call, on_start)
        market, menu = market_job.result(), menu_job.result()
        # Wave 2 builds on wave 1
        context = f"{brief}\nMarket findings: {market.model_dump_json()}\nMenu: {menu.model_dump_json()}"
        money_job = pool.submit(run_agent, api, "Financial Analyst", "Set the operating assumptions used to calculate food cost and break-even in the first listed neighborhood.", context, Assumptions, on_call, on_start)
        money = money_job.result()
        # The designer needs the budget, so it runs after the Financial Analyst.
        budget = f"{context}\nStartup capital: ${money.startup_capital:,.0f}. Floor area: {money.sqft} sq ft. Seats: {money.seats}."
        design_job = pool.submit(run_agent, api, "Interior Designer", "Create restaurant design concepts. Every fit-out estimate, including its upper end, must be at most 60% of the startup capital, leaving the rest for equipment, deposits, pre-opening and working capital.", budget, Design, on_call, on_start)
        brand_job = pool.submit(run_agent, api, "Marketing lead", "Create the branding and launch campaign. Never promise safety or suitability for everyone: no claims that food is allergen-free, safe for allergies, or suits every diet.", context, Marketing, on_call, on_start)
        design, brand = design_job.result(), brand_job.result()

    dishes = []
    for course, items in (("starter", menu.starters), ("main", menu.mains), ("dessert", menu.desserts)):
        dishes += [{**d.model_dump(), "id": len(dishes) + i + 1, "course": course} for i, d in enumerate(items)]
    return assemble(idea, market, menu, dishes, design, money, brand)


def assemble(idea, market, menu, dishes, design, money, brand) -> dict:
    a = money.model_dump()
    marketing = brand.model_dump()
    for poster in marketing["posters"]:
        poster["fg"] = readable(poster["bg"], poster["fg"])
    return json.loads(json.dumps({
        "brief": {
            "input": idea, "name": brand.name, "source": "claude",
            "seats": a["seats"], "sqft": a["sqft"], "opening": OPENING, "startup_capital": a["startup_capital"],
            "assumptions": {k: a[k] for k in (
                "turns_low", "turns_base", "turns_high", "nights_per_month", "labor_fixed",
                "labor_variable_pct", "other_fixed", "other_pct")},
        },
        "market": market.model_dump(),
        "menu": {"tasting_price": menu.tasting_price, "tasting_share": a["tasting_share"],
                 "beverage_per_cover": a["beverage_per_cover"], "beverage_cost_pct": a["beverage_cost_pct"],
                 "dishes": dishes},
        "design": design.model_dump(),
        "marketing": marketing,
    }))
