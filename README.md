# Car Insurance Claims Tracker

A simple menu program built with Python and MySQL.

## Problem
An insurer needs to keep track of customers and their claims.

## What it does
- Add customers and claims
- View claims
- Update a claim's status
- Delete a claim
- Show a friendly message if the customer doesn't exist

## Result
Claims are stored in one place, and each one is linked to a customer.

## How to run (Ubuntu / Codespaces)
```bash
sudo apt-get update
sudo apt-get install -y mysql-server
sudo service mysql start
sudo mysql < schema.sql
pip install mysql-connector-python
```

Run `sudo mysql`, then enter these with your own password:

```sql
CREATE USER 'claims_user'@'localhost' IDENTIFIED BY 'your_password';
GRANT SELECT, INSERT, UPDATE, DELETE ON insurance_db.* TO 'claims_user'@'localhost';
exit
```

Then run `python app.py`.