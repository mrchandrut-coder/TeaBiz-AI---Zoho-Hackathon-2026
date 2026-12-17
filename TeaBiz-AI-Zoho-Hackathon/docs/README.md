# TeaBiz AI — Integrated project (Phases 3–10)

**Purpose:** one integrated smart business management application extending the Friends Tea Kadai POS.

## Project structure
- `frontend-reference/` — preserved original POS/PWA files with an optional authenticated TeaBiz API cloud-sync control.
- `backend/` — FastAPI API, JWT authentication, SQLAlchemy models and PostgreSQL Docker setup.
- `render.yaml` — starting point for Render web service + PostgreSQL deployment.
- `.github/workflows/` — Python syntax/installation CI check.
- `docs/ROADMAP-AND-STATUS.md` — honest implementation and verification status.

## Backend quick start
1. Copy `backend/.env.example` to `backend/.env`.
2. Set unique strong values for `JWT_SECRET`, `ADMIN_PASSWORD`, `POSTGRES_PASSWORD`, and `CORS_ORIGINS`.
3. From the `backend` directory run `docker compose up --build`.
4. Open `http://localhost:8000/health` and `http://localhost:8000/docs`.
5. Log in at `POST /api/v1/auth/login`. Use the returned bearer token in Swagger.

For cloud hosting, review `render.yaml`. Configure all environment variables in the hosting dashboard; never commit `.env` or secrets.

## Frontend cloud sync
The preserved frontend has a **Cloud Sync** control. After deploying the API:
1. Publish the contents of `frontend-reference/` to a staging frontend.
2. Tap Cloud Sync and enter the API base URL, backend username and password.
3. The frontend sends queued sale records to `/api/v1/sales/sync`.
4. A queue entry is removed only after a successful response with the matching sale ID. Offline records stay on-device.

The older Google Sheets sync is retained. Do not clear its queue or the existing seven pending records during setup. Reconcile those separately before any migration.

## API endpoints
- `GET /health`
- `POST /api/v1/auth/login`, `GET /api/v1/auth/me`
- `GET/POST /api/v1/products`, `DELETE /api/v1/products/{id}`
- `POST /api/v1/sales/sync`, `GET /api/v1/sales`
- `GET /api/v1/inventory/low-stock`, `POST /api/v1/inventory/{id}/adjust`
- `GET /api/v1/analytics/summary`
- `GET /api/v1/inventory/forecast` (transparent 14-day moving-average baseline)
- `POST /api/v1/assistant/ask` (configured AI provider or explicit rules fallback)
- `GET /api/v1/automations/rules`
- `GET /api/v1/integrations/zoho/status`, `POST /api/v1/integrations/zoho/test`

## Important limitations
- Zoho OAuth and Creator/Flow/Zia data workflows are not activated without the user's Zoho account, regional OAuth domain, scopes and app identifiers. The endpoints report this honestly; they do not pretend to sync.
- AI answers use a configured OpenAI-compatible endpoint only when configured; otherwise the API returns a clearly labeled basic fallback.
- Inventory prediction is a baseline estimate, not a trained forecasting model. Current sales line matching uses product names; production requires stable product IDs and unit definitions.
- Automation rules are a catalog, not a running scheduler or notification delivery system yet.
- SQLAlchemy `create_all` is for initial development. Add Alembic migrations, backups, rate limiting, monitoring and a security review before production.
- Python compile checks do not prove that a live database, hosting provider, Zoho service or AI provider works.
