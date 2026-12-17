# Connect your Zoho One account to TeaBiz AI

**Account connection is not pre-authorized by this source package.** You must create OAuth credentials in your own Zoho account and add them privately to backend environment variables. Never send passwords, client secrets, refresh tokens or OTPs in ChatGPT.

## Recommended hackathon demo path: Zoho Creator + OAuth
1. Sign in to your Zoho One account and open Zoho Developer Console: https://api-console.zoho.in/
2. Create a Server-based application (OAuth client). Add the callback URL your chosen OAuth flow requires. Save Client ID and Client Secret securely.
3. For the Creator integration, create a Creator app with a `Sales` form and fields matching the mapping below. Record the app owner, app link name and form link name.
4. Use Zoho OAuth scopes appropriate to Creator record create/read, e.g. Creator application data scopes. Confirm exact scope syntax in the account's regional Zoho API console/documentation before authorizing.
5. Complete OAuth consent for your own account and obtain a refresh token with the required Creator scope. Keep it private.
6. Copy values into `backend/.env` locally or into Render's Environment dashboard. Do not commit `.env`.
7. Start API, visit `/docs`, test `GET /api/v1/integrations/zoho/status`, then `POST /api/v1/integrations/zoho/test`.
8. Create a sample sale in the API, then call `POST /api/v1/integrations/zoho/sales/{sale_id}`. Check the Creator Sales form record.

## Region
India accounts normally use `https://accounts.zoho.in` and `https://www.zohoapis.in`. If your Zoho account's API console shows another data center, use that region's accounts and API domains.

## Creator Sales form suggested fields
- Sale_ID (single line; unique)
- Sale_Date (date/time or single line)
- Total (currency/decimal)
- Payment_Method (single line)
- Items_JSON (multi-line)

The exact Creator form and API scopes must match your own app. This package uses a basic Creator record-create call and is not yet tested against your live tenant.

## What this build does / does not claim
- Includes API backend, product and sale storage, summary analytics, low-stock endpoint, OAuth refresh-token helper and Creator sale push endpoint.
- Does not connect to your Zoho account until you configure your credentials and Creator app metadata.
- Existing browser IndexedDB and seven previously pending Google Sheets sync records are not cleared or migrated.
- Validate all endpoints and field mappings in a staging environment before hackathon submission/production use.
