import sqlite3
import os
import time

# Database path
DB_PATH = os.path.join("database", "warehouse.db")


# Create robots table
def create_robot_table():

    conn = sqlite3.connect(DB_PATH)

    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS robots (

        robot_id TEXT PRIMARY KEY,
        pos_x INTEGER,
        pos_y INTEGER,
        status TEXT,
        carrying_product TEXT

    )
    """)

    conn.commit()
    conn.close()

    print("✅ Robots table ready")


# Robot Class
class Robot:

    def __init__(self, name):

        self.name = name
        self.position = [0, 0]
        self.status = "IDLE"
        self.carrying_product = None

    # Show robot status
    def show_status(self):

        print(f"\nRobot Name: {self.name}")
        print(f"Position: {self.position}")
        print(f"Status: {self.status}")
        print(f"Carrying: {self.carrying_product}")

    # Move robot
    def move_to(self, target_x, target_y):

        print(f"\n🚖 Moving robot to ({target_x}, {target_y})")

        self.status = "MOVING"

        while self.position[0] < target_x:
            self.position[0] += 1
            print(f"Moving... {self.position}")
            time.sleep(0.5)

        while self.position[0] > target_x:
            self.position[0] -= 1
            print(f"Moving... {self.position}")
            time.sleep(0.5)

        while self.position[1] < target_y:
            self.position[1] += 1
            print(f"Moving... {self.position}")
            time.sleep(0.5)

        while self.position[1] > target_y:
            self.position[1] -= 1
            print(f"Moving... {self.position}")
            time.sleep(0.5)

        self.status = "IDLE"

        print("✅ Robot reached destination")

    # Pick product
    def pick_product(self, product_name):

        self.status = "PICKING"

        print(f"\n📦 Picking product: {product_name}")

        time.sleep(1)

        self.carrying_product = product_name

        self.status = "IDLE"

        print("✅ Product picked")

    # Deliver product
    def deliver_product(self):

        if self.carrying_product is None:
            print("❌ No product to deliver")
            return

        self.status = "DELIVERING"

        print(f"\n🚚 Delivering: {self.carrying_product}")

        time.sleep(1)

        print("✅ Product delivered")

        self.carrying_product = None

        self.status = "IDLE"