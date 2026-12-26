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
    print("3. Add claim")
    print("4. Exit")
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
        cursor.execute("SELECT customer_id, name FROM customers")
        for customer in cursor.fetchall():
            print(customer)

        customer_id = input("Customer ID: ")
        description = input("What happened: ")
        amount = input("Amount: ")
        cursor.execute(
            "INSERT INTO claims (customer_id, description, amount, claim_date) "
            "VALUES (%s, %s, %s, CURDATE())",
            (customer_id, description, amount)
        )
        connection.commit()
        print("Claim added.")

    elif choice == "4":
        break      

connection.close()