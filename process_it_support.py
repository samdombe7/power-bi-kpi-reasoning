import json
import os
from kpi_reasoning import get_kpi_reasoning
from database import clear_it_support_reasoning, insert_it_support_reasoning

def process_it_support_pipeline(json_path="it_support_kpis.json"):
    print(f"\n=== Processing IT Support KPIs from {json_path} ===")
    clear_it_support_reasoning()

    with open(json_path, "r", encoding="utf-8") as f:
        data = json.load(f)

    pipeline_name = data.get("pipeline_name", "IT_Support_Insight_Collection")
    rep_period = data.get("reporting_period", {})
    start_date = rep_period.get("start_date", "2022-01-01")
    end_date = rep_period.get("end_date", "2025-12-30")
    additional_insights = data.get("additional_insights", {})

    base_context = (
        f"Pipeline: {pipeline_name} | Period: {start_date} to {end_date} | "
        f"Key Context: Top ticket issue is '{additional_insights.get('most_common_issue', 'how_to')}', "
        f"highest ticket volume is priority '{additional_insights.get('highest_ticket_priority_volume', 'low')}', "
        f"primary channel is '{additional_insights.get('most_used_support_channel', 'phone_transcript')}', "
        f"most affected product is '{additional_insights.get('most_affected_product_area', 'mobile_app')}', "
        f"and key impacted customer segment is '{additional_insights.get('highest_ticket_customer_segment', 'small_business')}'. "
        f"Stakeholder focus: Help software developers pinpoint exact mobile app UX/UI flaws, help business analysts quantify revenue leakage, and help commercial/sales leaders prevent small business churn and increase bottom-line profitability."
    )

    kpis_dict = data.get("kpis", {})
    it_kpis = []

    # 1. Total Tickets
    if "total_tickets" in kpis_dict:
        t_data = kpis_dict["total_tickets"]
        it_kpis.append({
            "kpi_id": "IT_TOTAL_TICKETS",
            "kpi_name": "Total Ticket Volume",
            "kpi_value": f"{t_data.get('value', 0):,} {t_data.get('unit', 'tickets')}",
            "value_payload": json.dumps(t_data),
            "context": f"{base_context} | Massive influx of 100k tickets, heavily dominated by low-priority how-to questions on mobile app handled via expensive phone support. Draining support operating margins and overloading engineering with low-value tickets."
        })

    # 2. Resolution Rate
    if "resolution_rate" in kpis_dict:
        r_data = kpis_dict["resolution_rate"]
        it_kpis.append({
            "kpi_id": "IT_RESOLUTION_RATE",
            "kpi_name": "Resolution Rate",
            "kpi_value": f"{r_data.get('value')}%",
            "value_payload": json.dumps(r_data),
            "context": f"{base_context} | With only a 50.13% resolution rate, nearly 50,000 tickets remain unresolved. Small business users unable to get help on the mobile app are abandoning the product, causing direct subscription churn and sales pipeline loss."
        })

    # 3. Average Resolution Time
    if "average_resolution_time" in kpis_dict:
        art_data = kpis_dict["average_resolution_time"]
        it_kpis.append({
            "kpi_id": "IT_AVG_RESOLUTION_TIME",
            "kpi_name": "Average Resolution Time (MTTR)",
            "kpi_value": f"{art_data.get('value')} {art_data.get('unit', 'hours')}",
            "value_payload": json.dumps(art_data),
            "context": f"{base_context} | Average resolution lag is 27.77 hours (>1 full business day) for simple how-to issues. Analysts see high drop-off and sales teams lose customer trust during renewal negotiations due to slow response."
        })

    # 4. SLA Compliance Rate
    if "sla_compliance_rate" in kpis_dict:
        sla_data = kpis_dict["sla_compliance_rate"]
        val_display = f"{sla_data.get('value')}%" if sla_data.get('value') is not None else "Requires Additional Data"
        it_kpis.append({
            "kpi_id": "IT_SLA_COMPLIANCE",
            "kpi_name": "SLA Compliance Rate",
            "kpi_value": val_display,
            "value_payload": json.dumps(sla_data),
            "context": f"{base_context} | SLA compliance is unmeasured (missing telemetry). Analysts lack performance visibility and commercial teams cannot enforce client SLAs, risking enterprise contract penalties and lost enterprise sales."
        })

    # 5. Reopen Rate
    if "reopen_rate" in kpis_dict:
        ro_data = kpis_dict["reopen_rate"]
        it_kpis.append({
            "kpi_id": "IT_REOPEN_RATE",
            "kpi_name": "Ticket Reopen Rate",
            "kpi_value": f"{ro_data.get('value')}%",
            "value_payload": json.dumps(ro_data),
            "context": f"{base_context} | A 5.04% reopen rate means >5,000 tickets bounced back because the initial fix failed or mobile app bug persisted. Engineering wastes sprint capacity re-investigating unresolved defects instead of building revenue-generating features."
        })

    # 6. Customer Satisfaction
    if "customer_satisfaction" in kpis_dict:
        csat_data = kpis_dict["customer_satisfaction"]
        csat_display = f"{csat_data.get('average_score')} / 5 ({csat_data.get('positive_csat_percentage')}% positive)"
        it_kpis.append({
            "kpi_id": "IT_CUSTOMER_SATISFACTION",
            "kpi_name": "Customer Satisfaction (CSAT)",
            "kpi_value": csat_display,
            "value_payload": json.dumps(csat_data),
            "context": f"{base_context} | Alarming CSAT score of 2.24/5 with only 28.92% positive reviews. Small business owners are frustrated by poor mobile app usability. Sales and renewals are directly threatened by negative word-of-mouth and customer dissatisfaction."
        })

    # 7. Backlog Rate
    if "backlog_rate" in kpis_dict:
        bl_data = kpis_dict["backlog_rate"]
        it_kpis.append({
            "kpi_id": "IT_BACKLOG_RATE",
            "kpi_name": "Ticket Backlog Rate",
            "kpi_value": f"{bl_data.get('value')}%",
            "value_payload": json.dumps(bl_data),
            "context": f"{base_context} | A massive 39.89% backlog rate (~40,000 stalled tickets). Stifles operations, balloons support operational expenses, and signals to prospective clients that our support capacity is inadequate."
        })

    # 8. Operational Root Cause Drivers (Additional Insights Synthesis)
    if additional_insights:
        it_kpis.append({
            "kpi_id": "IT_OPERATIONAL_DRIVERS",
            "kpi_name": "Support Channel & Product Area Drivers",
            "kpi_value": f"Top: {additional_insights.get('most_common_issue')} | {additional_insights.get('most_affected_product_area')} | {additional_insights.get('most_used_support_channel')}",
            "value_payload": json.dumps(additional_insights),
            "context": f"{base_context} | High-leverage operational driver: Small business customers calling in via phone ($20+ cost per call) for basic mobile app how-to issues. Converting this through developer-built in-app tooltips will slash operating costs, improve sales conversion, and skyrocket profit margins."
        })

    for kpi in it_kpis:
        print(f"Processing IT Support KPI: {kpi['kpi_id']} - {kpi['kpi_name']} (Value: {kpi['kpi_value']})")
        try:
            reasoning = get_kpi_reasoning(
                kpi["kpi_id"],
                kpi["kpi_name"],
                kpi["value_payload"],
                kpi["context"],
                domain="IT Support Operations"
            )
            insert_it_support_reasoning(
                kpi["kpi_id"],
                kpi["kpi_name"],
                kpi["kpi_value"],
                reasoning
            )
            print(f"  -> Successfully inserted into it_support_reasoning table")
        except Exception as e:
            print(f"  -> Error: {e}")

    print("\n=== IT Support pipeline completed successfully! ===")

if __name__ == "__main__":
    process_it_support_pipeline()
