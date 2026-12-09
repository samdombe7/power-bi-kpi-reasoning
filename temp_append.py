import json

with open('main.py', 'a', encoding='utf-8') as f:
    f.write('''

# ----------------- AMAZON -----------------
print("\\n=== Processing AMAZON KPIs ===")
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
''')
print("Successfully appended to main.py")
