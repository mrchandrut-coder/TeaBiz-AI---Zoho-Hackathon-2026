# TeaBiz AI — Integrated delivery status

This repository is a consolidated implementation base for Phases 3–10. A package being generated does not mean the hosted services, Zoho account, AI provider, or production workflows have been activated.

| Phase | Included in this build | Still needs real-world verification |
|---|---|---|
| 3 Backend | FastAPI, SQLAlchemy, PostgreSQL Docker config, JWT login | Deploy, connect real PostgreSQL, rotate secrets, load test |
| 4 POS integration | Browser cloud-login control; authenticated outbox replay; only removes a queued sale after matching API acknowledgement | Test against deployed API and reconcile legacy pending records |
| 5 Zoho | Credential/status endpoints and integration configuration slots | OAuth domain/scopes, Creator app/schema, real API calls and mapping |
| 6 AI assistant | Business context + optional OpenAI-compatible provider adapter + fallback | Add provider credentials and evaluate answers against real shop data |
| 7 Inventory intelligence | 14-day sales-demand baseline and reorder estimate endpoint | Product ID mapping, stock counts, seasonality, accuracy evaluation |
| 8 Automation | Rule catalog and event definitions | Actual notification channels, scheduled worker, retries and audit trail |
| 9 Security/testing | Password hashing, JWT, input validation, CORS config, CI compile check | Security review, migrations, backups, rate limits, integration tests |
| 10 Deployment | Render blueprint and Docker deployment files | User-owned hosting setup, DNS, environment secrets, monitoring and acceptance tests |

## Data safety
- Existing local sales, IndexedDB, Google Apps Script URL and Sheets queue are not cleared or migrated.
- The new API sync queue is only acknowledged and removed when the API returns success for the same sale ID.
- A queued record whose local sale cannot be found is retained for manual review.
- Do not replace the currently published GitHub Pages site until staging tests pass.
