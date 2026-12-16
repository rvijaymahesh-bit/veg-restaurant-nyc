# Premium vegetarian restaurant launch (Manhattan)

This is a business planning project, not a software project.

## How the work runs
The main session is the coordinator. It reads `brief.md`, sends specialists (`.claude/agents/`) out in parallel, reconciles their findings, and writes `plan/launch-plan.md`.

- Wave 1 (parallel): market-location, concept-menu, legal-permits
- Wave 2 (parallel, after wave 1): finance, operations, brand-marketing

## Rules for every agent
- Read `brief.md` first. Do not change it; only the coordinator does.
- Write only to your own file in `workstreams/`.
- Cite a source URL and date for every market figure, fee or rule. Label estimates as estimates.
- End with: key findings, assumptions used, open questions for the owner.
