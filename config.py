import mysql.connector

db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="root",
    database="restaurant_db"
)

cursor = db.cursor()
print("Database Connected Successfully!")