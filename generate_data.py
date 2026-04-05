import psycopg2
import json

# Connect to PostgreSQL

conn = psycopg2.connect(
dbname="dam_project",
user="postgres",
password="postsu",
host="localhost",
port="5432"
)

cur = conn.cursor()

# Fetch recent logs

cur.execute("""
SELECT user_id, query_text, status, timestamp
FROM activity_logs
ORDER BY timestamp DESC
LIMIT 10
""")

logs = cur.fetchall()

# Fetch alerts

cur.execute("""
SELECT user_id, alert_type, description, severity
FROM alerts
ORDER BY timestamp DESC
""")

alerts = cur.fetchall()

# Convert to JSON format

data = {
"logs": [
{
"user_id": row[0],
"query_text": row[1],
"status": row[2],
"timestamp": str(row[3])
}
for row in logs
],
"alerts": [
{
"user_id": row[0],
"alert_type": row[1],
"description": row[2],
"severity": row[3]
}
for row in alerts
]
}

# Save to file

with open("data.json", "w") as f:
    json.dump(data, f, indent=4)

print("Data exported to data.json successfully!")

cur.close()
conn.close()
