
import csv
import os
import getpass
import mysql.connector

FOLDER = r"C:\Airline_Project"

FILES = {
    "airports": "Airports.csv",
    "aircraft_fleet": "Aircraft_Fleet.csv",
    "routes": "Routes.csv",
    "flights": "Flights_1000.csv"
}

password = getpass.getpass("Enter your MySQL root password: ")

try:
    conn = mysql.connector.connect(
        host="localhost",
        port=3306,
        user="root",
        password=password,
        database="indigo_ops_db"
    )

    cursor = conn.cursor()

    for table, filename in FILES.items():
        path = os.path.join(FOLDER, filename)

        print(f"\nImporting {filename}...")

        with open(path, "r", encoding="utf-8-sig", newline="") as file:
            reader = csv.reader(file)
            headers = next(reader)

            columns = ", ".join(f"`{h}`" for h in headers)
            placeholders = ", ".join(["%s"] * len(headers))

            query = (
                f"INSERT INTO `{table}` ({columns}) "
                f"VALUES ({placeholders})"
            )

            rows = []
            for row in reader:
                rows.append(tuple(
                    value if value.strip() != "" else None
                    for value in row
                ))

            cursor.executemany(query, rows)
            conn.commit()

            print(f"Successfully imported {cursor.rowcount} rows.")

    print("\nALL FOUR FILES IMPORTED SUCCESSFULLY!")

    cursor.close()
    conn.close()

except Exception as error:
    print("\nIMPORT ERROR:", error)
