
import requests
import sqlite3
from datetime import datetime

# Step 1: Connect to customer API
url = "https://jsonplaceholder.typicode.com/users"

try:

    response = requests.get(url, timeout=15)
    response.raise_for_status()

    customers = response.json()

    print("Customer data retrieved:", len(customers))

    # Step 2: Create local database
    connection = sqlite3.connect("customers.db")

    cursor = connection.cursor()

    # Step 3: Create customer table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS customers (
            id INTEGER PRIMARY KEY,
            name TEXT,
            email TEXT,
            city TEXT
        )
    """)

    # Step 4: Create synchronisation log table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS sync_log (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            action TEXT,
            customer_id INTEGER,
            sync_time TEXT
        )
    """)

    # Step 5: Process each customer
    for customer in customers:

        customer_id = customer["id"]
        name = customer["name"]
        email = customer["email"]
        city = customer["address"]["city"]

        # Check whether customer already exists
        cursor.execute(
            "SELECT email, name, city FROM customers WHERE id = ?",
            (customer_id,)
        )

        existing = cursor.fetchone()

        if existing is None:

            # Insert new customer
            cursor.execute("""
                INSERT INTO customers (id, name, email, city)
                VALUES (?, ?, ?, ?)
            """, (customer_id, name, email, city))

            action = "Inserted"

        elif existing != (email, name, city):

            # Update existing customer
            cursor.execute("""
                UPDATE customers
                SET name = ?, email = ?, city = ?
                WHERE id = ?
            """, (name, email, city, customer_id))

            action = "Updated"

        else:

            action = "Unchanged"

        # Step 6: Record synchronisation activity
        cursor.execute("""
            INSERT INTO sync_log (action, customer_id, sync_time)
            VALUES (?, ?, ?)
        """, (action, customer_id, str(datetime.now())))

        print(action, "Customer:", name)

    # Step 7: Save changes
    connection.commit()

    print("\nData synchronisation completed!")

    # Step 8: Display customer count
    cursor.execute("SELECT COUNT(*) FROM customers")

    total = cursor.fetchone()[0]

    print("Total customers in database:", total)

    connection.close()

except requests.exceptions.RequestException as e:

    print("API error:", e)

except sqlite3.Error as e:

    print("Database error:", e)
