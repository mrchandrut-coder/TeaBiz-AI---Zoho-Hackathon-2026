# TeaBiz AI ☕🤖

**AI-powered tea shop billing and business management system — built for the Zoho Hackathon 2026.**

TeaBiz AI modernizes a traditional tea shop POS with fast billing, offline-first operation, sales tracking, analytics, and a planned Zoho cloud integration.

> **Project status:** Core POS and offline/online workflows are in progress/working. Backend and Zoho integration scaffolding are prepared. Final Zoho One account configuration and live integration testing depend on official test-account access expected in January 2027.

## ✨ Features

- **Point of Sale (POS):** Add items, calculate totals, and record sales.
- **Offline-first workflow:** Continue billing when the internet is unavailable, with queued synchronization planned/implemented in the existing app workflow.
- **Online synchronization:** Sync queued sales when connectivity returns, subject to the configured sync service.
- **Backend API:** FastAPI service structure for sales, products, and business data.
- **Database support:** PostgreSQL configuration for persistent backend storage.
- **Sales analytics:** API foundation for sales summaries and reporting.
- **Low-stock insights:** Endpoint foundation for inventory monitoring.
- **Zoho integration foundation:** OAuth refresh-token helper and Zoho Creator record-push endpoint, awaiting credentials and account-specific form configuration.
- **AI-ready configuration:** Environment-based configuration placeholders for future AI features.

## 🧰 Technology Stack

| Layer | Technology |
|---|---|
| POS frontend | HTML, CSS, JavaScript |
| Offline support | Service Worker and browser-side storage (existing app workflow) |
| Backend | Python, FastAPI |
| Database | PostgreSQL |
| Cloud deployment setup | Render blueprint / deployment configuration |
| Zoho integration | Zoho OAuth and Zoho Creator API |
| Version control | Git and GitHub |

## 🏗️ Architecture

```text
Tea Shop Staff
     |
     v
TeaBiz AI POS (Browser)
     |-- Billing and totals
     |-- Offline workflow / queued sales
     |-- Existing sync workflow
     |
     v
TeaBiz AI Backend (FastAPI)
     |-- Sales & Products APIs
     |-- Analytics APIs
     |-- Inventory / low-stock APIs
     |
     v
PostgreSQL Database
     |
     v
Zoho Creator API
     |-- OAuth authentication
     |-- Sales record sync
     |-- Zoho-side business workflows
```

**Note:** The architecture describes the planned integration. Verify each service and endpoint in your own environment before presenting it as a fully deployed live system.

## 📁 Project Structure

```text
TeaBiz-AI/
├── index.html
├── manifest.json
├── service-worker.js
├── Code.gs
├── backend/
│   ├── app/
│   │   ├── main.py
│   │   └── ...
│   ├── requirements.txt
│   ├── .env.example
│   └── README.md
├── docker-compose.yml
├── render.yaml
├── README.md
└── docs/
    ├── ROADMAP-AND-STATUS.md
    ├── PHASE-3-STATUS.md
    └── ZOHO-ONE-CONNECTION-GUIDE.md
```

*The exact folder names may differ slightly depending on the ZIP version you upload.*

## 🚀 Run Locally

### 1. Clone the repository

```bash
git clone https://github.com/YOUR-GITHUB-USERNAME/TeaBiz-AI.git
cd TeaBiz-AI
```

### 2. Run the POS frontend

For a simple local test, open `index.html` in a browser or serve the project with a local static web server.

### 3. Configure the backend

```bash
cd backend
python -m venv .venv
```

Activate the environment:

**Windows**
```bash
.venv\Scripts\activate
```

**Linux / macOS**
```bash
source .venv/bin/activate
```

Install dependencies and configure environment variables:

```bash
pip install -r requirements.txt
cp .env.example .env
```

Edit `.env` with your local database and service configuration. Never commit real credentials.

### 4. Start the API

```bash
uvicorn app.main:app --reload
```

Open the FastAPI interactive API documentation at:

```text
http://127.0.0.1:8000/docs
```

### 5. Start PostgreSQL

If the project includes Docker Compose:

```bash
docker compose up -d
```

Check the project's backend setup guide for the exact database configuration and migration steps.

## 🔗 Zoho Integration

TeaBiz AI includes the foundation for connecting to **Zoho Creator** through Zoho OAuth.

The live connection requires:
1. Access to the official Zoho One test account.
2. A Zoho API Console OAuth client.
3. A Zoho Creator application and target form.
4. Correct OAuth scopes and a refresh token.
5. Environment variables configured securely in the backend.
6. End-to-end testing of sales record creation and sync.

See `docs/ZOHO-ONE-CONNECTION-GUIDE.md` for setup details.

**Do not publish** your Zoho Client Secret, refresh token, API keys, passwords, or `.env` file.

## 🗺️ Roadmap

- [x] Existing POS interface and billing workflow
- [x] Offline/online workflow foundation
- [x] FastAPI backend scaffold
- [x] PostgreSQL configuration
- [x] Sales, analytics, and inventory API foundations
- [x] Zoho OAuth and Creator integration scaffolding
- [ ] Configure official Zoho One test account
- [ ] Test OAuth authentication against the Zoho account
- [ ] Verify Zoho Creator form and field mapping
- [ ] Test end-to-end sales synchronization
- [ ] Validate offline queue behavior and conflict/error handling
- [ ] Complete final QA and hackathon demo

## 🎯 Hackathon Goal

Build a practical digital solution for small tea shops that combines easy billing, reliable offline operation, business insights, and connected cloud workflows—using Zoho services as the integration platform.

## 📸 Screenshots & Demo

_Add screenshots of the POS, billing flow, offline mode, analytics, and Zoho integration here as these features are tested._

## 👨‍💻 Author

**T. Chandru**  
BCA Student | Full-Stack Developer | Founder, Code.Studio

- GitHub: [mrchandrut-coder](https://github.com/mrchandrut-coder)
- Portfolio: [Personal Portfolio](https://mrchandrut-coder.github.io/Personal-portfolio/)
- Code.Studio: [Project Website](https://mrchandrut-coder.github.io/Code.Studio/#contact)

## ⚠️ Disclaimer

This repository is a hackathon development project. Some integrations and cloud workflows may require account credentials, deployment, configuration, or further testing before they are production-ready. Do not use real customer or payment data until security, backup, and reliability requirements have been reviewed.

---

**TeaBiz AI — Smarter Billing. Better Business. ☕**
