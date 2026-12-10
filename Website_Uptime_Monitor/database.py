
import mysql.connector

connection = mysql.connector.connect(
    host="localhost",
    user="root",
    password="YourNewStrongPassword123!",
    database="website_monitor"
)

if connection.is_connected():
    print("MySQL connected successfully!")

connection.close()
