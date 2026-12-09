# Implementation Guide: KPI Reasoning & Power BI Pipelines

This document details the end-to-end architecture, database schemas, prompt engineering rules, and operational workflows implemented across the `kpi-reasoning` project.

---

## 1. Core Reasoning Engine (`kpi_reasoning.py`)

Every pipeline routes KPI payloads through `get_kpi_reasoning(kpi_id, kpi_name, kpi_value, context="", domain="Business Analytics")`:
- **Model:** `gpt-4o-mini`
- **Temperature:** `0.3` (deterministic, factual retention of numbers and entity names)
- **Response Format:** `{"type": "json_object"}` (guarantees valid JSON matching each table's schema)
- **Prompt Assembly:** Combines `get_system_prompt(domain)` and `build_user_prompt(...)` from `prompts.py`.

---

## 2. Database Layer (`database.py`)

Uses `mysql-connector-python` and credentials from `.env` (`MYSQL_HOST`, `MYSQL_USER`, `MYSQL_PASSWORD`, `MYSQL_DB`).
Helper `ensure_str(val)` normalizes lists into bulleted lines (`• ...`) and nested dicts into `• key: value` lines so Power BI text visuals render cleanly without `[object Object]` or JSON strings.

### Table Schemas

#### A. Standard Reasoning Schema
Used by:
- `cummins_reasoning` (`clear_cummins_reasoning`, `insert_cummins_reasoning`)
- `inventory_reasoning` (`clear_inventory_reasoning`, `insert_inventory_reasoning`)
- `service_reasoning` (`clear_service_reasoning`, `insert_service_reasoning`)
- `targets_vs_actuals_reasoning` (`clear_targets_vs_actuals_reasoning`, `insert_targets_vs_actuals_reasoning`, aliased as `clear_sales_vstarget_reasoning` / `insert_sales_vstarget_reasoning`)

```sql
CREATE TABLE <table_name> (
    id INT AUTO_INCREMENT PRIMARY KEY,
    kpi_id VARCHAR(255),
    kpi_name VARCHAR(255),
    issue TEXT,
    impact TEXT,
    action TEXT,
    implementation TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
```

#### B. Amazon E-Commerce Schema (`amazon_reasoning`)
```sql
CREATE TABLE amazon_reasoning (
    id INT AUTO_INCREMENT PRIMARY KEY,
    kpi_id VARCHAR(255),
    kpi_name VARCHAR(255),
    summary TEXT,
    reasoning TEXT,
    action_plan TEXT,
    implementation TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
```

#### C. IT Support Operations Schema (`it_support_reasoning`)
Extended with `kpi_value` and `insight` columns so Power BI cards and narrative tables can display both the quantitative metric and an executive insight alongside the root-cause analysis and suggested fix:

```sql
CREATE TABLE it_support_reasoning (
    id INT AUTO_INCREMENT PRIMARY KEY,
    kpi_id VARCHAR(255),
    kpi_name VARCHAR(255),
    kpi_value VARCHAR(255),
    insight TEXT,
    issue TEXT,
    impact TEXT,
    action TEXT,
    implementation TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
```

---

## 3. Domain Pipelines & Prompt Design (`prompts.py`)

### Pipeline 1: Cummins Sales & Revenue (`cummins_kpis.json`)
- **Domain:** `"Sales and Revenue"`
- **Extracted KPIs (`main.py`):**
  - `CUMMINS_REV_Q` — Most recent quarter revenue, gross profit, and QoQ growth
  - `CUMMINS_SEG_MARGIN` — Lowest gross-margin business segment
  - `CUMMINS_REG_DISC` — Region with highest average discount percentage
  - `CUMMINS_BIZ_MIX` — New vs. repeat revenue mix
  - `CUMMINS_COLL_RISK` — Business segment with highest overdue collections percentage

### Pipeline 2: Cummins Inventory (`inventory_kpi_cummins.json`)
- **Domain:** `"Supply Chain and Inventory"` (uses default prompt branch)
- **Extracted KPIs (`main.py`):** Iterates `kpis[]` (`INV_KPI_1` ... `INV_KPI_N`), enriching context with `Critical` status flags, `weakest_suppliers`, and `value_by_category`.

### Pipeline 3: Cummins Service (`service_kpi_cummins.json`)
- **Domain:** `"Service Operations"` (uses default prompt branch)
- **Extracted KPIs (`main.py`):** Iterates `kpis[]` (`SRV_KPI_1` ... `SRV_KPI_N`), enriching context with `by_priority`, `by_technician_skill`, and `value_by_center`.

### Pipeline 4: Amazon E-Commerce (`kpis.json`)
- **Domain:** `"E-commerce and Retail"`
- **Extracted KPIs (`main.py`):** `AMZ_HEADLINE`, `AMZ_CAT_*` (category quadrants), and `AMZ_MARGIN_RISK` (top 3 margin-risk products).

### Pipeline 5: Targets vs Actuals (`targets_vs_actuals_kpis.json`)
- **Domain:** `"Target vs Actual Performance"`
- **Extracted KPIs (`main.py`):** Iterates `kpis` dictionary (`TVA_*`), preserving exact dollar gaps, attainment percentages, MMR price variances, regional managers, and underperforming dealers.

### Pipeline 6: IT Support Operations (`it_support_kpis.json` & `process_it_support.py`)
- **Domain:** `"IT Support Operations"`
- **Extracted KPIs (`process_it_support.py`):**
  1. `IT_TOTAL_TICKETS` — Total Ticket Volume (`100,000 tickets`)
  2. `IT_RESOLUTION_RATE` — Resolution Rate (`50.13%`)
  3. `IT_AVG_RESOLUTION_TIME` — Average Resolution Time / MTTR (`27.77 hours`)
  4. `IT_SLA_COMPLIANCE` — SLA Compliance Rate (`Requires Additional Data` when `null`)
  5. `IT_REOPEN_RATE` — Ticket Reopen Rate (`5.04%`)
  6. `IT_CUSTOMER_SATISFACTION` — Customer Satisfaction (`2.24 / 5 (28.92% positive)`)
  7. `IT_BACKLOG_RATE` — Ticket Backlog Rate (`39.89%`)
  8. `IT_OPERATIONAL_DRIVERS` — Synthesis of `additional_insights` (`how_to`, `low` priority, `phone_transcript`, `mobile_app`, `small_business`)
- **Stakeholder-Focused & Humanized Prompt Rules (`prompts.py`):**
  - Written for **Software Developers** (pinpointing UX/UI friction, tooltips, bug fixes), **Business Analysts** (telemetry, drop-offs, SLA tracking), and **Commercial/Sales Leaders** (preventing small-business churn and protecting margins).
  - Explicitly forbids passive corporate boilerplate such as *"The IT support and product teams should collaborate"* or *"teams should work together"*.
  - Enforces a 2-line `implementation` format starting with `Cause: ` on line 1 and `We need to ` on line 2 (without job-title prefixes or filler).

---

## 4. Power BI Integration

1. In Power BI Desktop, select **Get Data → MySQL database**.
2. Connect to `localhost` (or your host) and database `kpi_db`.
3. Select the reasoning tables (e.g., `it_support_reasoning`, `targets_vs_actuals_reasoning`, `cummins_reasoning`, `inventory_reasoning`, `service_reasoning`, `amazon_reasoning`).
4. Bind `kpi_name`, `kpi_value`, `insight`, `issue`, `impact`, `action`, and `implementation` to Card, Matrix, or Table visuals.
5. Re-run `python process_it_support.py` or `python main.py` whenever source JSON files are updated, then click **Refresh** in Power BI.

---

## 5. Daily / Scheduled Execution Checklist

1. Verify MySQL (`MySQL80`) is running on port `3306`.
2. Update the relevant `.json` input file if new metrics are available.
3. Run:
   - `python process_it_support.py` (for IT Support only), or
   - `python main.py` (for all datasets).
4. Refresh Power BI.
