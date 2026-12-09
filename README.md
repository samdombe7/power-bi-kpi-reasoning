# KPI Reasoning & Power BI Narrative Pipeline

An automated Python + OpenAI + MySQL analytics pipeline that transforms raw KPI JSON datasets across multiple business domains into structured, human-readable executive insights, root-cause analyses, suggested fixes, and concrete implementation plans—ready for direct consumption in **Power BI**.

---

## Architecture Overview

```
JSON KPI Datasets ──▶ Domain Context Builders (main.py / process_it_support.py)
                              │
                              ▼
                   OpenAI GPT-4o-mini (kpi_reasoning.py + prompts.py)
                              │  Structured JSON Output
                              ▼
                   MySQL Database: kpi_db (database.py)
                              │
                              ▼
                   Power BI Dashboards (DirectQuery / Import)
```

---

## Supported Pipelines & MySQL Tables

| Domain | Input File | Pipeline Runner | MySQL Table (`kpi_db`) | Key Output Columns |
| :--- | :--- | :--- | :--- | :--- |
| **Cummins Sales & Revenue** | `cummins_kpis.json` | `main.py` | `cummins_reasoning` | `kpi_id`, `kpi_name`, `issue`, `impact`, `action`, `implementation` |
| **Cummins Inventory** | `inventory_kpi_cummins.json` | `main.py` | `inventory_reasoning` | `kpi_id`, `kpi_name`, `issue`, `impact`, `action`, `implementation` |
| **Cummins Service** | `service_kpi_cummins.json` | `main.py` | `service_reasoning` | `kpi_id`, `kpi_name`, `issue`, `impact`, `action`, `implementation` |
| **Amazon E-Commerce** | `kpis.json` | `main.py` | `amazon_reasoning` | `kpi_id`, `kpi_name`, `summary`, `reasoning`, `action_plan`, `implementation` |
| **Targets vs Actuals (FY Plan)** | `targets_vs_actuals_kpis.json` | `main.py` | `targets_vs_actuals_reasoning` | `kpi_id`, `kpi_name`, `issue`, `impact`, `action`, `implementation` |
| **IT Support Operations** | `it_support_kpis.json` | `process_it_support.py` / `main.py` | `it_support_reasoning` | `kpi_id`, `kpi_name`, `kpi_value`, `insight`, `issue`, `impact`, `action`, `implementation` |

---

## Project Structure

- `main.py` — Master orchestrator that runs all six KPI pipelines sequentially.
- `process_it_support.py` — Standalone runner for the **IT Support Insight Collection** pipeline.
- `kpi_reasoning.py` — OpenAI Chat Completions wrapper (`gpt-4o-mini`, `temperature=0.3`, JSON-enforced output).
- `prompts.py` — Domain-specific system prompts and user prompt builder (`get_system_prompt`, `build_user_prompt`).
- `database.py` — MySQL connection helper and `clear_*` / `insert_*` table operations.
- `*.json` / `sales_vs_targets.csv` — Source KPI payloads and raw sales-vs-targets data.
- `IMPLEMENTATION.md` — Detailed technical breakdown of schemas, prompt engineering, and Power BI integration.
- `.env.example` — Environment variable template (copy to `.env` before running).
- `requirements.txt` — Python package dependencies.

---

## Setup & Installation

### 1. Clone and install dependencies
```bash
git clone <your-repo-url>
cd kpi-reasoning
pip install -r requirements.txt
```

### 2. Configure environment variables
Copy `.env.example` to `.env` and fill in your credentials:
```ini
OPENAI_API_KEY=your_openai_api_key_here
MYSQL_HOST=localhost
MYSQL_USER=root
MYSQL_PASSWORD=your_mysql_password_here
MYSQL_DB=kpi_db
```
> **Security Note:** `.env` is excluded via `.gitignore` so API keys and database passwords are never committed.

### 3. Ensure MySQL is running
On Windows, verify the `MySQL80` service is started (`services.msc` or `net start MySQL80` in an Administrator terminal) and that database `kpi_db` exists:
```sql
CREATE DATABASE IF NOT EXISTS kpi_db;
```

---

## Running the Pipelines

- **Run only the IT Support pipeline:**
  ```bash
  python process_it_support.py
  ```

- **Run all pipelines:**
  ```bash
  python main.py
  ```

Each script drops and recreates its target MySQL table(s) cleanly and inserts freshly generated reasoning rows. Once complete, click **Refresh** in Power BI to pull the updated records from `kpi_db`.
