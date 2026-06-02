import sqlite3
import os

# Database path
DB_PATH = os.path.join("database", "warehouse.db")


# Connect database
def connect_db():

    conn = sqlite3.connect(DB_PATH)
    return conn


# Create orders table
def create_orders_table():

    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS orders (
        order_id INTEGER PRIMARY KEY AUTOINCREMENT,
        product_id TEXT NOT NULL,
        quantity INTEGER NOT NULL,
        status TEXT NOT NULL
    )
    """)

    conn.commit()
    conn.close()

    print("✅ Orders table ready")


# Create new order
def create_order(product_id, quantity):

    conn = connect_db()
    cursor = conn.cursor()

    # Check product exists
    cursor.execute("""
    SELECT quantity FROM products
    WHERE id = ?
    """, (product_id,))

    product = cursor.fetchone()

    if product is None:

        print("❌ Product not found")
        conn.close()
        return

    available_quantity = product[0]

    # Check stock
    if available_quantity < quantity:

        print("❌ Not enough stock")
        conn.close()
        return

    # Create order
    cursor.execute("""
    INSERT INTO orders (product_id, quantity, status)
    VALUES (?, ?, ?)
    """, (product_id, quantity, "PENDING"))

    # Update inventory
    new_quantity = available_quantity - quantity

    cursor.execute("""
    UPDATE products
    SET quantity = ?
    WHERE id = ?
    """, (new_quantity, product_id))

    conn.commit()

    print("✅ Order created successfully")

    conn.close()


# View all orders
def view_orders():

    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
    SELECT * FROM orders
    """)

    orders = cursor.fetchall()

    conn.close()

    return orders


# Update order status
def update_order_status(order_id, status):

    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
    UPDATE orders
    SET status = ?
    WHERE order_id = ?
    """, (status, order_id))

    conn.commit()
    conn.close()

    print("✅ Order status updated")


# Search order
def search_order(order_id):

    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
    SELECT * FROM orders
    WHERE order_id = ?
    """, (order_id,))

    order = cursor.fetchone()

    conn.close()

    return order