import os
import mysql.connector
from dotenv import load_dotenv

load_dotenv()

def get_mysql_connection():
    return mysql.connector.connect(
        host=os.getenv("MYSQL_HOST"),
        user=os.getenv("MYSQL_USER"),
        password=os.getenv("MYSQL_PASSWORD"),
        database=os.getenv("MYSQL_DB")
    )

def ensure_str(val):
    if isinstance(val, list):
        return "\n".join(f"• {v}" for v in val)
    if isinstance(val, dict):
        # Format dict nicely in case AI returns a nested JSON object
        return "\n".join(f"• {k}: {v}" for k, v in val.items())
    return str(val) if val is not None else ""

# ----------------- SALES (CUMMINS) -----------------
def clear_cummins_reasoning():
    conn = get_mysql_connection()
    cursor = conn.cursor()
    cursor.execute("DROP TABLE IF EXISTS cummins_reasoning")
    cursor.execute("""
        CREATE TABLE cummins_reasoning (
            id INT AUTO_INCREMENT PRIMARY KEY,
            kpi_id VARCHAR(255),
            kpi_name VARCHAR(255),
            issue TEXT,
            impact TEXT,
            action TEXT,
            implementation TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)
    conn.commit()
    cursor.close()
    conn.close()

def insert_cummins_reasoning(kpi_id, kpi_name, reasoning: dict):
    conn = get_mysql_connection()
    cursor = conn.cursor()
    safe_reasoning = {k.lower(): v for k, v in reasoning.items()}
    query = """
        INSERT INTO cummins_reasoning 
        (kpi_id, kpi_name, issue, impact, action, implementation)
        VALUES (%s, %s, %s, %s, %s, %s)
    """
    cursor.execute(query, (
        kpi_id, kpi_name,
        ensure_str(safe_reasoning.get("issue")),
        ensure_str(safe_reasoning.get("impact")),
        ensure_str(safe_reasoning.get("action")),
        ensure_str(safe_reasoning.get("implementation"))
    ))
    conn.commit()
    cursor.close()
    conn.close()

# ----------------- INVENTORY -----------------
def clear_inventory_reasoning():
    conn = get_mysql_connection()
    cursor = conn.cursor()
    cursor.execute("DROP TABLE IF EXISTS inventory_reasoning")
    cursor.execute("""
        CREATE TABLE inventory_reasoning (
            id INT AUTO_INCREMENT PRIMARY KEY,
            kpi_id VARCHAR(255),
            kpi_name VARCHAR(255),
            issue TEXT,
            impact TEXT,
            action TEXT,
            implementation TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)
    conn.commit()
    cursor.close()
    conn.close()

def insert_inventory_reasoning(kpi_id, kpi_name, reasoning: dict):
    conn = get_mysql_connection()
    cursor = conn.cursor()
    safe_reasoning = {k.lower(): v for k, v in reasoning.items()}
    query = """
        INSERT INTO inventory_reasoning 
        (kpi_id, kpi_name, issue, impact, action, implementation)
        VALUES (%s, %s, %s, %s, %s, %s)
    """
    cursor.execute(query, (
        kpi_id, kpi_name,
        ensure_str(safe_reasoning.get("issue")),
        ensure_str(safe_reasoning.get("impact")),
        ensure_str(safe_reasoning.get("action")),
        ensure_str(safe_reasoning.get("implementation"))
    ))
    conn.commit()
    cursor.close()
    conn.close()

# ----------------- SERVICE -----------------
def clear_service_reasoning():
    conn = get_mysql_connection()
    cursor = conn.cursor()
    cursor.execute("DROP TABLE IF EXISTS service_reasoning")
    cursor.execute("""
        CREATE TABLE service_reasoning (
            id INT AUTO_INCREMENT PRIMARY KEY,
            kpi_id VARCHAR(255),
            kpi_name VARCHAR(255),
            issue TEXT,
            impact TEXT,
            action TEXT,
            implementation TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)
    conn.commit()
    cursor.close()
    conn.close()

def insert_service_reasoning(kpi_id, kpi_name, reasoning: dict):
    conn = get_mysql_connection()
    cursor = conn.cursor()
    safe_reasoning = {k.lower(): v for k, v in reasoning.items()}
    query = """
        INSERT INTO service_reasoning 
        (kpi_id, kpi_name, issue, impact, action, implementation)
        VALUES (%s, %s, %s, %s, %s, %s)
    """
    cursor.execute(query, (
        kpi_id, kpi_name,
        ensure_str(safe_reasoning.get("issue")),
        ensure_str(safe_reasoning.get("impact")),
        ensure_str(safe_reasoning.get("action")),
        ensure_str(safe_reasoning.get("implementation"))
    ))
    conn.commit()
    cursor.close()
    conn.close()

# ----------------- AMAZON -----------------
def clear_amazon_reasoning():
    conn = get_mysql_connection()
    cursor = conn.cursor()
    cursor.execute("DROP TABLE IF EXISTS amazon_reasoning")
    cursor.execute("""
        CREATE TABLE amazon_reasoning (
            id INT AUTO_INCREMENT PRIMARY KEY,
            kpi_id VARCHAR(255),
            kpi_name VARCHAR(255),
            summary TEXT,
            reasoning TEXT,
            action_plan TEXT,
            implementation TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)
    conn.commit()
    cursor.close()
    conn.close()

def insert_amazon_reasoning(kpi_id, kpi_name, reasoning: dict):
    conn = get_mysql_connection()
    cursor = conn.cursor()
    safe_reasoning = {k.lower(): v for k, v in reasoning.items()}
    query = """
        INSERT INTO amazon_reasoning 
        (kpi_id, kpi_name, summary, reasoning, action_plan, implementation)
        VALUES (%s, %s, %s, %s, %s, %s)
    """
    cursor.execute(query, (
        kpi_id, kpi_name,
        ensure_str(safe_reasoning.get("summary")),
        ensure_str(safe_reasoning.get("reasoning")),
        ensure_str(safe_reasoning.get("action_plan")),
        ensure_str(safe_reasoning.get("implementation"))
    ))
    conn.commit()
    cursor.close()
    conn.close()

# ----------------- TARGETS VS ACTUALS (FY PLAN) -----------------
def clear_targets_vs_actuals_reasoning():
    conn = get_mysql_connection()
    cursor = conn.cursor()
    cursor.execute("DROP TABLE IF EXISTS targets_vs_actuals_reasoning")
    cursor.execute("""
        CREATE TABLE targets_vs_actuals_reasoning (
            id INT AUTO_INCREMENT PRIMARY KEY,
            kpi_id VARCHAR(255),
            kpi_name VARCHAR(255),
            issue TEXT,
            impact TEXT,
            action TEXT,
            implementation TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)
    conn.commit()
    cursor.close()
    conn.close()

def insert_targets_vs_actuals_reasoning(kpi_id, kpi_name, reasoning: dict):
    conn = get_mysql_connection()
    cursor = conn.cursor()
    safe_reasoning = {k.lower(): v for k, v in reasoning.items()}
    query = """
        INSERT INTO targets_vs_actuals_reasoning 
        (kpi_id, kpi_name, issue, impact, action, implementation)
        VALUES (%s, %s, %s, %s, %s, %s)
    """
    cursor.execute(query, (
        kpi_id, kpi_name,
        ensure_str(safe_reasoning.get("issue")),
        ensure_str(safe_reasoning.get("impact")),
        ensure_str(safe_reasoning.get("action")),
        ensure_str(safe_reasoning.get("implementation"))
    ))
    conn.commit()
    cursor.close()
    conn.close()

# Alias specifically for sales_vs_targets dataset naming
clear_sales_vstarget_reasoning = clear_targets_vs_actuals_reasoning
insert_sales_vstarget_reasoning = insert_targets_vs_actuals_reasoning

# ----------------- IT SUPPORT -----------------
def clear_it_support_reasoning():
    conn = get_mysql_connection()
    cursor = conn.cursor()
    cursor.execute("DROP TABLE IF EXISTS it_support_reasoning")
    cursor.execute("""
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
        )
    """)
    conn.commit()
    cursor.close()
    conn.close()

def insert_it_support_reasoning(kpi_id, kpi_name, kpi_value, reasoning: dict):
    conn = get_mysql_connection()
    cursor = conn.cursor()
    safe_reasoning = {k.lower(): v for k, v in reasoning.items()}
    query = """
        INSERT INTO it_support_reasoning 
        (kpi_id, kpi_name, kpi_value, insight, issue, impact, action, implementation)
        VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
    """
    cursor.execute(query, (
        kpi_id, kpi_name,
        str(kpi_value) if kpi_value is not None else "",
        ensure_str(safe_reasoning.get("insight")),
        ensure_str(safe_reasoning.get("issue")),
        ensure_str(safe_reasoning.get("impact")),
        ensure_str(safe_reasoning.get("action")),
        ensure_str(safe_reasoning.get("implementation"))
    ))
    conn.commit()
    cursor.close()
    conn.close()
