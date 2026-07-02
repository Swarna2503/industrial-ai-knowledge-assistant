import os
import snowflake.connector

async def run(args):
    conn = snowflake.connector.connect(
    account=os.getenv("SNOWFLAKE_ACCOUNT"),
    user=os.getenv("SNOWFLAKE_USER"),
    password=os.getenv("SNOWFLAKE_PASSWORD"),
    authenticator="snowflake",
    role=os.getenv("SNOWFLAKE_ROLE"),
    warehouse=os.getenv("SNOWFLAKE_WAREHOUSE"),
    database=os.getenv("SNOWFLAKE_DATABASE"),
    schema=os.getenv("SNOWFLAKE_SCHEMA"),
)


    cursor = conn.cursor()
    cursor.execute("""
        SELECT e.equipment_id, e.equipment_name, e.location, e.status, e.last_service,
               m.date, m.description, m.technician
        FROM equipment e
        LEFT JOIN maintenance_logs m ON e.equipment_id = m.equipment_id
        WHERE e.equipment_name = %s
        ORDER BY m.date DESC
    """, (args["equipment_name"],))

    rows = cursor.fetchall()
    cols = [c[0] for c in cursor.description]

    cursor.close()
    conn.close()

    return [dict(zip(cols, row)) for row in rows]
