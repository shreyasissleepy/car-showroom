import mysql.connector

conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="password",
    database="car_showroom"
)

cursor = conn.cursor()