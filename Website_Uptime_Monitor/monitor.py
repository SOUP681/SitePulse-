
import requests
import time
import csv
import mysql.connector
from datetime import datetime

from websites import websites

# Connect to MySQL
connection = mysql.connector.connect(
    host="localhost",
    user="root",
    password="YourNewStrongPassword123!",
    database="website_monitor"
)

cursor = connection.cursor()

# Open CSV file
with open("website_data.csv", "a", newline="") as file:

    writer = csv.writer(file)

    if file.tell() == 0:
        writer.writerow([
            "Website",
            "Status Code",
            "Response Time",
            "Website Status",
            "Timestamp"
        ])

    for url in websites:

        print("Checking:", url)

        start = time.time()

        try:
            response = requests.get(url, timeout=10)
            end = time.time()

            response_time = round((end - start) * 1000, 2)

            if response.ok:
                status = "UP"
            else:
                status = "HTTP ERROR"

            status_code = response.status_code

        except requests.exceptions.RequestException:
            response_time = None
            status_code = None
            status = "DOWN"

        timestamp = datetime.now()

        # Save data in CSV
        writer.writerow([
            url,
            status_code,
            response_time,
            status,
            timestamp
        ])

        # Insert data into MySQL
        sql = """
        INSERT INTO website_checks
        (website, status_code, response_time, website_status, timestamp)
        VALUES (%s, %s, %s, %s, %s)
        """

        values = (
            url,
            status_code,
            response_time,
            status,
            timestamp
        )

        cursor.execute(sql, values)

        print("Website Status:", status)
        print("Response Time:", response_time)
        print("--------------------------------")

# Save MySQL records
connection.commit()

cursor.close()
connection.close()

print("Data saved successfully in CSV and MySQL!")
