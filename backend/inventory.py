import sqlite3
import os

# Database path
DB_PATH = os.path.join("database", "warehouse.db")


# Connect database
def connect_db():
    conn = sqlite3.connect(DB_PATH)
    return conn


# Create products table
def create_table():

    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS products (
        id TEXT PRIMARY KEY,
        name TEXT NOT NULL,
        shelf TEXT NOT NULL,
        quantity INTEGER NOT NULL
    )
    """)

    conn.commit()
    conn.close()

    print("✅ Products table ready")


# Add product
def add_product(product_id, name, shelf, quantity):

    conn = connect_db()
    cursor = conn.cursor()

    try:
        cursor.execute("""
        INSERT INTO products (id, name, shelf, quantity)
        VALUES (?, ?, ?, ?)
        """, (product_id, name, shelf, quantity))

        conn.commit()

        print("✅ Product added successfully")

    except sqlite3.IntegrityError:
        print("❌ Product ID already exists")

    conn.close()


# View all products
def view_products():

    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM products")

    products = cursor.fetchall()

    conn.close()

    return products


# Search product
def search_product(product_id):

    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
    SELECT * FROM products
    WHERE id = ?
    """, (product_id,))

    product = cursor.fetchone()

    conn.close()

    return product


# Update quantity
def update_quantity(product_id, new_quantity):

    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
    UPDATE products
    SET quantity = ?
    WHERE id = ?
    """, (new_quantity, product_id))

    conn.commit()
    conn.close()

    print("✅ Quantity updated")


# Delete product
def delete_product(product_id):

    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
    DELETE FROM products
    WHERE id = ?
    """, (product_id,))

    conn.commit()
    conn.close()

    print("✅ Product deleted")