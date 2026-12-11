# Relay.io: Incident & Release Reliability Platform

A multi-tenant SaaS that links production incidents to the releases that caused
them, so engineering teams can see **which deploys break things and how fast
they recover.**

**Live demo:** [your-app.vercel.app](https://multi-tenant-ticketing-delta.vercel.app/). Click **"Try the live demo"** (no sign-up).

![CI](https://github.com/gr98765/multi-tenant-ticketing/actions/workflows/ci.yml/badge.svg)

## The problem

When a deploy breaks production, teams scramble to find which release caused
it. Afterwards, managers still can't answer: *Are our releases getting riskier?
Which service breaks most? How fast do we recover?* That information is
scattered across chat threads.

Relay.io records every deploy and incident in one place, links them, and turns
them into two **DORA metrics** engineering organizations use to measure
delivery performance:

- **Change failure rate:** % of deploys that caused an incident
- **Mean time to recovery (MTTR):** average time from incident to fix

## Results

| What | Result |
|---|---|
| Reliability query at scale (1.1M rows, p50) | **656 ms → 6.5 ms** (~100× faster) |
| Main dashboard (p50) | **118 ms → 11 ms** (~11× faster) |
| Automated tests | **6 → 46**, coverage **79% → 97%** (CI fails under 90%) |
| Tenant isolation | 18 isolation tests: another company tries 10 actions on your data by ID, **all blocked** |
| Database access | Row-level security on **all 6 tables** |

Benchmark results are saved in [`backend/scripts/benchmark_before.json`](backend/scripts/benchmark_before.json)
and [`benchmark_after.json`](backend/scripts/benchmark_after.json). The 79% baseline
is the original commit (`ad9b736`); run `pytest --cov=app` there to reproduce it.

## Features

- **Multi-tenant workspaces:** each company's data is isolated by organization
- **Services, releases, incidents:** severity levels, assignment, live update timeline
- **Release → incident linking:** pick the release that caused an incident
- **Reliability dashboard:** change failure rate and MTTR per service, 7/30/90 days
- **Role-based access:** owners manage services and team; members work incidents
- **One-click demo:** visitors explore a sample company as a member; it resets every 3 days

## Tech stack

| Layer | Tools |
|---|---|
| Frontend | React (Vite), deployed on **Vercel** |
| Backend | FastAPI (Python), SQLAlchemy, JWT auth, 24 REST endpoints, deployed on **Render** |
| Database | PostgreSQL on **Supabase** |
| CI/CD | GitHub Actions: ruff lint, pytest on Postgres, 90% coverage gate, frontend build |
| Testing | Pytest (46 tests), synthetic data seeding, benchmarking |

## Engineering highlights

**Query performance.** Benchmarked on synthetic data (200 orgs, 966K releases,
157K incidents). `EXPLAIN ANALYZE` showed full-table scans, so I added composite
indexes matching the tenant + time-window filters and rewrote two queries with
`LATERAL` joins to read only the rows needed. Results are identical; tests prove it.

**Tenant isolation.** Every query is scoped by organization. A test suite has a
second company try to read, edit, assign or delete the first company's data;
every attempt must fail and leave the data unchanged.

**Security fixes.** Password hashes were leaking through the team API; incidents
could be assigned to another company's user or linked to its release; owner-only
actions weren't enforced; Supabase's auto-generated API exposed every table.
All fixed and covered by tests.

**Correct metrics.** Fixed "resolved in the last 30 days" counting all time,
reopened incidents keeping their old fix time, and time windows shifting with
the database's time zone.

## Run locally

```bash
# needs backend/.env with SECRET_KEY=any-random-string
docker compose up --build        # API: localhost:8000/docs · Web: localhost:5173
```

```bash
cd backend
pytest --cov=app                                      # tests (needs Postgres)
python -m scripts.seed --orgs 200 --days 365 --reset  # big synthetic dataset (test DB only)
python -m scripts.benchmark --runs 50 --explain        # measure dashboard speed
```

Environment variables: `DATABASE_URL`, `SECRET_KEY`, `CORS_ORIGINS` (backend),
`VITE_API_URL` (frontend).