# Premium vegetarian restaurant, Manhattan

1. Confirm the assumptions in `brief.md`.
2. Open this folder in Claude Code so the agents load.
3. Ask: "Run wave 1".
4. Review `workstreams/`, then ask: "Run wave 2".
5. The combined plan lands in `plan/launch-plan.md`.

## Launch planner app

Vue 3 + Vite frontend, FastAPI backend, in-memory JSON data (`server/data/`).

    ./scripts/start.sh        # app: http://localhost:3100  API docs: http://localhost:8101/docs
    cd server && uv run pytest ../tests/backend

The Generate page calls Claude with the key in `server/.env` (never commit that file); the result is saved to `server/data/generated.json`. All figures are estimates, not researched data. Restart the backend after editing the JSON.

## Evals

Golden set: `evals/golden_set.json`. Run from `server/`: `uv run python ../evals/run_evals.py` (billed). Add `--variant v2` for a new run to compare; cases already in that variant are skipped.
Reports: `.claude/hillclimb/launch-plan/agents.html` (by agent) and `report.html` (by case).
