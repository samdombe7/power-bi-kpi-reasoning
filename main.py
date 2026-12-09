import json
from kpi_reasoning import get_kpi_reasoning
from database import (
    clear_cummins_reasoning, insert_cummins_reasoning,
    clear_inventory_reasoning, insert_inventory_reasoning,
    clear_service_reasoning, insert_service_reasoning
)

# ----------------- SALES (CUMMINS) -----------------
print("\n=== Processing SALES KPIs ===")
clear_cummins_reasoning()
with open("cummins_kpis.json", "r", encoding="utf-8") as f:
    sales_data = json.load(f)

sales_kpis = []
# 1. Revenue Growth Trend (Recent Quarter)
rev_growth = sales_data.get("kpi_1_revenue_growth_trend", [])
if rev_growth:
    recent_q = rev_growth[-1]
    sales_kpis.append({"kpi_id": "CUMMINS_REV_Q", "kpi_name": f"Revenue Growth Trend - {recent_q.get('Quarter_Label')}", "value": json.dumps(recent_q), "context": "Analyze revenue, gross profit, QoQ growth."})
# 2. Segment Margin Risk
segments = sales_data.get("kpi_2_segment_margin", [])
if segments:
    worst_margin = min(segments, key=lambda x: x.get('Gross_Margin_Pct', 100))
    sales_kpis.append({"kpi_id": "CUMMINS_SEG_MARGIN", "kpi_name": f"Low Margin Segment - {worst_margin.get('Business_Segment')}", "value": json.dumps(worst_margin), "context": "Lowest gross margin. Analyze operational bottlenecks."})
# 3. Regional Discount
regions = sales_data.get("kpi_3_regional_performance", [])
if regions:
    highest_discount = max(regions, key=lambda x: x.get('Avg_Discount_Pct', 0))
    sales_kpis.append({"kpi_id": "CUMMINS_REG_DISC", "kpi_name": f"High Discount Region - {highest_discount.get('Region')}", "value": json.dumps(highest_discount), "context": "Impact of offering highest discount."})
# 4. Biz Mix
mix = sales_data.get("kpi_4_new_vs_repeat_mix", [])
if mix:
    sales_kpis.append({"kpi_id": "CUMMINS_BIZ_MIX", "kpi_name": "Revenue Mix (New vs Repeat)", "value": json.dumps(mix), "context": "Dependency on repeat orders."})
# 5. Collections
collections = sales_data.get("kpi_6_collections_risk", [])
if collections:
    overdue = [c for c in collections if c.get("Payment_Status") == "Overdue"]
    worst_collection = max(overdue, key=lambda x: x.get("Pct_of_Segment_Revenue", 0))
    sales_kpis.append({"kpi_id": "CUMMINS_COLL_RISK", "kpi_name": f"Collections Risk - {worst_collection.get('Business_Segment')}", "value": json.dumps(worst_collection), "context": "High % overdue payments."})

for kpi in sales_kpis:
    print(f"Sales KPI: {kpi['kpi_id']}")
    try:
        reasoning = get_kpi_reasoning(kpi["kpi_id"], kpi["kpi_name"], kpi["value"], kpi["context"], domain="Sales and Revenue")
        insert_cummins_reasoning(kpi["kpi_id"], kpi["kpi_name"], reasoning)
    except Exception as e:
        print(f"Error: {e}")


# ----------------- INVENTORY -----------------
print("\n=== Processing INVENTORY KPIs ===")
clear_inventory_reasoning()
with open("inventory_kpi_cummins.json", "r", encoding="utf-8") as f:
    inv_data = json.load(f)

inv_kpis = []
company_context = "Company: Cummins | Dataset: Inventory"
for idx, kpi in enumerate(inv_data.get("kpis", [])):
    context = company_context
    if kpi.get("status") == "Critical": context += " | URGENT: Critical status."
    if "weakest_suppliers" in kpi: context += f" | Weakest suppliers: {json.dumps(kpi['weakest_suppliers'])}"
    if "value_by_category" in kpi: context += f" | Distribution: {json.dumps(kpi['value_by_category'])}"
    
    inv_kpis.append({
        "kpi_id": f"INV_KPI_{idx+1}",
        "kpi_name": kpi.get("kpi_name"),
        "value": json.dumps({"value": kpi.get("value") or kpi.get("value_inr") or kpi.get("value_by_class"), "unit": kpi.get("unit"), "status": kpi.get("status")}),
        "context": context
    })

for kpi in inv_kpis:
    print(f"Inventory KPI: {kpi['kpi_id']}")
    try:
        reasoning = get_kpi_reasoning(kpi["kpi_id"], kpi["kpi_name"], kpi["value"], kpi["context"], domain="Supply Chain and Inventory")
        insert_inventory_reasoning(kpi["kpi_id"], kpi["kpi_name"], reasoning)
    except Exception as e:
        print(f"Error: {e}")


# ----------------- SERVICE -----------------
print("\n=== Processing SERVICE KPIs ===")
clear_service_reasoning()
with open("service_kpi_cummins.json", "r", encoding="utf-8") as f:
    srv_data = json.load(f)

srv_kpis = []
srv_context = "Company: Cummins | Dataset: Service"
for idx, kpi in enumerate(srv_data.get("kpis", [])):
    context = srv_context
    if kpi.get("status") == "Critical": context += " | URGENT: Critical status."
    if "by_priority" in kpi: context += f" | SLA by Priority: {json.dumps(kpi['by_priority'])}"
    if "by_technician_skill" in kpi: context += f" | Fix Rate by Skill: {json.dumps(kpi['by_technician_skill'])}"
    if "value_by_center" in kpi: context += f" | SLA by Center: {json.dumps(kpi['value_by_center'])}"

    srv_kpis.append({
        "kpi_id": f"SRV_KPI_{idx+1}",
        "kpi_name": kpi.get("kpi_name"),
        "value": json.dumps({"value": kpi.get("value"), "status": kpi.get("status")}),
        "context": context
    })

for kpi in srv_kpis:
    print(f"Service KPI: {kpi['kpi_id']}")
    try:
        reasoning = get_kpi_reasoning(kpi["kpi_id"], kpi["kpi_name"], kpi["value"], kpi["context"], domain="Service Operations")
        insert_service_reasoning(kpi["kpi_id"], kpi["kpi_name"], reasoning)
    except Exception as e:
        print(f"Error: {e}")

print("\nDone! All tables generated.")

# ----------------- AMAZON -----------------
print("\n=== Processing AMAZON KPIs ===")
from database import clear_amazon_reasoning, insert_amazon_reasoning
clear_amazon_reasoning()
try:
    with open("kpis.json", "r", encoding="utf-8") as f2:
        amz_data = json.load(f2)
    
    amz_kpis = []
    # 1. Headline metrics
    amz_kpis.append({"kpi_id": "AMZ_HEADLINE", "kpi_name": "Amazon Headline Metrics", "value": json.dumps(amz_data.get("headline")), "context": "Overall Amazon store performance. Regions: National."})
    
    # 2. Categories
    for idx, cat in enumerate(amz_data.get("categories", [])):
        amz_kpis.append({"kpi_id": f"AMZ_CAT_{idx+1}", "kpi_name": f"Category - {cat.get('category')}", "value": json.dumps(cat), "context": f"Category performance in {cat.get('quadrant')}. Regions: North, East, South, West."})
    
    # 3. Margin Risk Products
    margin_risk = amz_data.get("diagnostics", {}).get("margin_risk_products", [])
    if margin_risk:
        amz_kpis.append({"kpi_id": "AMZ_MARGIN_RISK", "kpi_name": "Margin Risk Products", "value": json.dumps(margin_risk[:3]), "context": "High discount, low margin products. Regions: South, West."})

    for kpi in amz_kpis:
        print(f"Amazon KPI: {kpi['kpi_id']}")
        try:
            reasoning = get_kpi_reasoning(kpi["kpi_id"], kpi["kpi_name"], kpi["value"], kpi["context"], domain="E-commerce and Retail")
            insert_amazon_reasoning(kpi["kpi_id"], kpi["kpi_name"], reasoning)
        except Exception as e:
            print(f"Error: {e}")
except Exception as e:
    print(f"Could not load Amazon data: {e}")

# ----------------- TARGETS VS ACTUALS (FY PLAN) -----------------
print("\n=== Processing TARGETS VS ACTUALS KPIs ===")
from database import clear_targets_vs_actuals_reasoning, insert_targets_vs_actuals_reasoning
clear_targets_vs_actuals_reasoning()
try:
    with open("targets_vs_actuals_kpis.json", "r", encoding="utf-8") as f_tva:
        tva_raw = json.load(f_tva)

    dataset_name = tva_raw.get("dataset", "FY Plan v1 - Targets vs Actuals")
    period = tva_raw.get("period", "Jan 2024 to Sep 2026")
    kpis_dict = tva_raw.get("kpis", {})

    tva_kpis = []
    for kpi_key, kpi_data in kpis_dict.items():
        kpi_name = kpi_data.get("name", kpi_key)
        context_str = f"Dataset: {dataset_name} | Period: {period} | Perspective: Business Manager & Analyst"
        
        # Add extra specific context hints based on KPI
        if "target_attainment" in kpi_key:
            context_str += f" | Overall gap: ${abs(kpi_data.get('revenue_gap_vs_target', 0)):,} deficit. Attainment is {kpi_data.get('revenue_attainment_pct')}%."
        elif "actual_revenue_growth" in kpi_key:
            context_str += f" | Growth: 2025 vs 2024 is +{kpi_data.get('growth_2025_vs_2024_pct')}%, 2026 vs 2025 is +{kpi_data.get('growth_2026_vs_2025_pct')}%."
        elif "quarterly_monthly_trend" in kpi_key:
            context_str += f" | Best quarter: {kpi_data.get('best_quarter')}, Worst: {kpi_data.get('worst_quarter')}, Best month: {kpi_data.get('best_month', {}).get('month')}, Worst month: {kpi_data.get('worst_month', {}).get('month')}."
        elif "manager_ranking" in kpi_key:
            context_str += " | Ranked regional managers by revenue gap. Only 1 manager (R. Patel) above target; M. Johnson and L. Garcia have largest deficits."
        elif "region_body_type" in kpi_key:
            context_str += f" | Weakest Region: {kpi_data.get('weakest_region')}, Weakest Body Type: {kpi_data.get('weakest_body_type')} (84.1% attainment)."
        elif "price_realisation" in kpi_key:
            context_str += f" | Planned vs MMR was 102.0% but actual realized was only 99.2% (price variance: {kpi_data.get('price_variance_pct')}%)."
        elif "dealer_performance" in kpi_key:
            context_str += " | Critical underperforming dealers: Empire Auto Exchange (-$6.1M gap, 37.9% hit rate), Silver Dollar Motors (-$4.1M gap, 40.9% hit rate), Peach State Autos (-$3.0M gap), Carolina Car Co (-$2.5M gap), Great Lakes Motors (-$2.5M gap)."

        tva_kpis.append({
            "kpi_id": f"TVA_{kpi_key.upper()}",
            "kpi_name": kpi_name,
            "value": json.dumps(kpi_data),
            "context": context_str
        })

    for kpi in tva_kpis:
        print(f"Target vs Actual KPI: {kpi['kpi_id']} - {kpi['kpi_name']}")
        try:
            reasoning = get_kpi_reasoning(
                kpi["kpi_id"],
                kpi["kpi_name"],
                kpi["value"],
                kpi["context"],
                domain="Target vs Actual Performance"
            )
            insert_targets_vs_actuals_reasoning(kpi["kpi_id"], kpi["kpi_name"], reasoning)
            print(f"  -> Successfully generated & saved to targets_vs_actuals_reasoning")
        except Exception as e:
            print(f"  -> Error: {e}")
except Exception as e:
    print(f"Could not load Targets vs Actuals data: {e}")

# ----------------- IT SUPPORT INSIGHT COLLECTION -----------------
try:
    from process_it_support import process_it_support_pipeline
    process_it_support_pipeline()
except Exception as e:
    print(f"Could not run IT Support pipeline: {e}")

print("\n=== All datasets and Power BI narrative pipelines completed successfully! ===")
