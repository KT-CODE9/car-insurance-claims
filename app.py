from getpass import getpass
import mysql.connector

connection = mysql.connector.connect(
    host="localhost",
    user="claims_user",
    password=getpass("Database password: "),
    database="insurance_db"
)
cursor = connection.cursor()

while True:
    print("\n1. View claims")
    print("2. Add customer")
    print("3. Exit")
    choice = input("Choose: ")

    if choice == "1":
        cursor.execute("SELECT * FROM claims")
        for claim in cursor.fetchall():
            print(claim)

    elif choice == "2":
        name = input("Name: ")
        phone = input("Phone: ")
        cursor.execute(
            "INSERT INTO customers (name, phone) VALUES (%s, %s)",
            (name, phone)
        )
        connection.commit()
        print("Customer added.")

    elif choice == "3":
        break

connection.close()