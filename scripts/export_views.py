
import mysql.connector
import csv
import os
import getpass

OUTPUT_FOLDER = r"C:\Airline_Project\PowerBI_Exports"

VIEWS = [
    "vw_executive_kpis",
    "vw_route_performance",
    "vw_delay_causes",
    "vw_aircraft_utilization",
    "vw_daily_trends"
]

os.makedirs(OUTPUT_FOLDER, exist_ok=True)

password = getpass.getpass("Enter MySQL root password: ")

conn = mysql.connector.connect(
    host="localhost",
    port=3306,
    user="root",
    password=password,
    database="indigo_ops_db"
)

cursor = conn.cursor()

for view in VIEWS:
    print(f"\nExporting {view}...")

    cursor.execute(f"SELECT * FROM `{view}`")

    columns = [col[0] for col in cursor.description]
    rows = cursor.fetchall()

    filename = view.replace("vw_", "").title().replace("_", "_") + ".csv"
    filepath = os.path.join(OUTPUT_FOLDER, filename)

    with open(filepath, "w", newline="", encoding="utf-8-sig") as file:
        writer = csv.writer(file)
        writer.writerow(columns)
        writer.writerows(rows)

    print(f"SUCCESS: {filename} ({len(rows)} rows)")

cursor.close()
conn.close()

print("\nALL FIVE VIEWS EXPORTED SUCCESSFULLY!")
print("Location:", OUTPUT_FOLDER)
