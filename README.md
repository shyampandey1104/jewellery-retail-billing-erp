    # SwarnaERP Jewellery Showroom, Karigar & GST Billing ERP

    > Full-Stack Jewellery ERP — Live Gold Rates, HUID Hallmarked Stock, Karigar Metal Ledger & 3% GST POS

    ![Stack](https://img.shields.io/badge/Stack-React%20%2B%20FastAPI%20%2B%20Frappe-0f172a?style=flat-square)
    ![Frontend](https://img.shields.io/badge/Frontend-React%2018%20%2B%20Tailwind%20CSS-2563eb?style=flat-square)
    ![License](https://img.shields.io/badge/License-MIT-10b981?style=flat-square)

    ## Architecture Overview

    ```mermaid
    flowchart LR
        UI["React 18 + Vite + Tailwind Dashboard"] -->|REST JSON| API["FastAPI + SQLAlchemy Backend"]
        API --> DB["Persistent Database / Seed Engine"]
        API -.->|Optional Sync| FRAPPE[Frappe / ERPNext App DocTypes]
    ```

    ## Core Modules Included

    - **HUID Ornament Stock** (`/api/ornaments`): Manage Ornament records with real-time search, creation modal, status workflows, and deletion.
- **Karigar Job Work** (`/api/karigar_ledger`): Manage Karigar Order records with real-time search, creation modal, status workflows, and deletion.
- **Showroom GST Billing** (`/api/invoices`): Manage Jewellery Invoice records with real-time search, creation modal, status workflows, and deletion.
- **Gold Saving Schemes** (`/api/schemes`): Manage Scheme Account records with real-time search, creation modal, status workflows, and deletion.

    ## REST API Reference

    | Methods | Endpoint | Description |
    | --- | --- | --- |
    | `GET` | `/health` | Service health check |
    | `GET` | `/api/dashboard` | Real-time KPI & record count summary |
    | `GET / POST / DELETE` | `/api/ornaments` | Full CRUD for HUID Ornament Stock |
| `GET / POST / DELETE` | `/api/karigar_ledger` | Full CRUD for Karigar Job Work |
| `GET / POST / DELETE` | `/api/invoices` | Full CRUD for Showroom GST Billing |
| `GET / POST / DELETE` | `/api/schemes` | Full CRUD for Gold Saving Schemes |

    ## Quick Start

    ### 1. Run Backend API
    ```bash
    cd backend && pip install -r requirements.txt && uvicorn app.main:app --reload --port 8009
    ```

    ### 2. Run React Frontend
    ```bash
    cd frontend
    npm install
    npm run dev
    ```

    ### 3. Run with Docker Compose
    ```bash
    docker compose up --build
    ```

    ### Frappe / ERPNext Bench Installation
    ```bash
    bench get-app https://github.com/shyampandey1104/jewellery-retail-billing-erp
    bench --site your-site.local install-app swarna_erp
    ```

    ## Project Structure

    ```text
    jewellery-retail-billing-erp/
    ├── backend/          # FastAPI + SQLAlchemy REST API, models, seed data & tests
    ├── frontend/         # React 18 + Vite + Tailwind CSS + Recharts Dashboard
    ├── frappe_app/       # Frappe / ERPNext custom DocTypes & whitelisted APIs
    ├── docker-compose.yml
    └── README.md
    ```

    ## Author

    Built by **Shyamkumar Pandey** ([@shyampandey1104](https://github.com/shyampandey1104)).
