import os, json
from openai import OpenAI
from dotenv import load_dotenv
from prompts import get_system_prompt, build_user_prompt

load_dotenv()
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def get_kpi_reasoning(kpi_id, kpi_name, kpi_value, context="", domain="Business Analytics"):
    response = client.chat.completions.create(
        model="gpt-4o-mini",   # or gpt-4o for higher quality reasoning
        messages=[
            {"role": "system", "content": get_system_prompt(domain)},
            {"role": "user", "content": build_user_prompt(kpi_id, kpi_name, kpi_value, context)}
        ],
        temperature=0.3,
        response_format={"type": "json_object"}   # forces valid JSON
    )
    return json.loads(response.choices[0].message.content)