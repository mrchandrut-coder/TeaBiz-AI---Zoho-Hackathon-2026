# TeaBiz AI — Phase 3 Backend Foundation

This milestone adds an isolated FastAPI + PostgreSQL backend foundation. The existing Phase 1–2 frontend is included unchanged under `frontend-reference/` for integration reference. **The current POS is not yet pointed at this API**, so your live app, browser database, Google Sheets URL, and pending sync queues are not modified by this package.

## Included API

- `GET /health` — health check
- `POST /api/v1/auth/login` and `GET /api/v1/auth/me` — JWT authentication
- `GET /api/v1/products`, `POST /api/v1/products`, `DELETE /api/v1/products/{id}` — product management
- `POST /api/v1/sales/sync` — idempotent sale ingestion using the existing client sale ID
- `GET /api/v1/sales` — sales history
- `GET /api/v1/inventory/low-stock` — low-stock list
- `POST /api/v1/inventory/{product_id}/adjust` — stock adjustment with movement history
- Interactive API docs at `/docs`

## Run locally with Docker

1. Install Docker Desktop.
2. Copy `.env.example` to `.env`.
3. Set `POSTGRES_PASSWORD` to a strong unique password in `.env`.
4. Change `JWT_SECRET` to a long random secret (32+ characters) and change `ADMIN_PASSWORD` before starting.
5. Set `DATABASE_URL` in `.env` to `postgresql+psycopg://teabiz:change_this_password@localhost:5432/teabiz` for local app configuration; Compose overrides the API container URL to use the database service.
6. Run `docker compose up --build`.
7. Open `http://localhost:8000/health` and `http://localhost:8000/docs`.
8. Sign in at `POST /api/v1/auth/login` using the admin credentials from `.env`. Click Authorize in `/docs` and enter the returned token as a Bearer token.

For a local Python-only smoke run, create a virtual environment, install `requirements.txt`, copy `.env.example` to `.env`, set `DATABASE_URL=sqlite:///./teabiz_dev.db`, set a new JWT secret/admin password, then run `uvicorn app.main:app --reload` from the `backend/` folder.

## Existing POS sale format

The sale sync endpoint accepts the current TeaBiz POS shape: `id`, `timestamp`, `items` (`name`, `qty`, `price`, `subtotal`), `total`, and `payment` (`method`, `cash`, `upi`). Repeating the same sale ID returns `duplicate: true` and does not create another sale row.

## Important safety and deployment notes

- This backend is a development foundation, not a deployed production service.
- Do not paste production credentials into chat or commit `.env`.
- Do not expose PostgreSQL publicly. Deploy API behind HTTPS and restrict CORS to the actual frontend origin.
- The default admin values are placeholders; change them before running.
- Current backend uses SQLAlchemy `create_all` for the initial development setup. Add Alembic migrations before production upgrades.
- Inventory is currently adjusted explicitly; sale ingestion does not automatically deduct stock yet. That needs product-ID mapping and a confirmed stock policy.
- The frontend is intentionally not auto-switched to this backend. First test API locally, then configure a deployed HTTPS API URL and implement a safe authenticated sync adapter. Keep the existing offline outbox and Google Sheets route until parity and migration tests pass.
- The Google Apps Script URL and pending sales in the existing browser are not touched by this package.

## Next Phase 3 tasks

1. Run and verify API/database locally.
2. Import the existing 43 product catalogue without overwriting local edits.
3. Export/reconcile pending local sales and Google Sheets records before migration.
4. Add frontend token management and API sync with retry/backoff.
5. Test offline -> online replay, duplicate retries, and database recovery.
6. Add Alembic migrations, role/permissions, rate limiting, audit logs, and production deployment configuration.
