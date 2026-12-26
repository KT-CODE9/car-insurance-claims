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
    print("4. Update claim status")
    print("5. Delete claim")
    print("6. Exit")
    choice = input("Choose: ")

    if choice == "1":
        cursor.execute("SELECT * FROM claims")
        print("claim_id | customer_id | description | amount | date | status")
        for claim in cursor.fetchall():
            print(*claim, sep=" | ")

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

        try:
            cursor.execute(
                "INSERT INTO claims (customer_id, description, amount, claim_date) "
                "VALUES (%s, %s, %s, CURDATE())",
                (customer_id, description, amount)
            )
            connection.commit()
            print("Claim added.")
        except mysql.connector.IntegrityError:
            print("Customer not found. Please try again.")

    elif choice == "4":
        claim_id = input("Claim ID: ")
        status = input("New status (Approved/Rejected): ")
        cursor.execute(
            "UPDATE claims SET status = %s WHERE claim_id = %s",
            (status, claim_id)
        )
        connection.commit()
        print("Status updated.")

    elif choice == "5":
        claim_id = input("Claim ID to delete: ")
        sure = input("Are you sure? (yes/no): ")
        if sure == "yes":
            cursor.execute(
                "DELETE FROM claims WHERE claim_id = %s",
                (claim_id,)
            )
            connection.commit()
            print("Claim deleted.")

    elif choice == "6":
        break
connection.close()