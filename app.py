from getpass import getpass
import mysql.connector

connection = mysql.connector.connect(
    host="localhost",
    user="claims_user",
    password=getpass("Database password: "),
    database="insurance_db"
)

cursor = connection.cursor()
cursor.execute("SELECT * FROM claims")

for claim in cursor.fetchall():
    print(claim)

connection.close()