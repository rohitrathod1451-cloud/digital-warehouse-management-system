from backend.inventory import *
from backend.orders import *
from backend.robot import *
from backend.automation import process_order

# -----------------------------
# CREATE DATABASE TABLES
# -----------------------------

create_table()

create_orders_table()

create_robot_table()

# -----------------------------
# CREATE ROBOT
# -----------------------------

robot = Robot("Robo_1")

print("\n✅ Smart Warehouse System Started")

# -----------------------------
# MAIN MENU
# -----------------------------

while True:

    print("""

========= SMART WAREHOUSE =========

1. Add Product
2. View Products

3. Create Order
4. View Orders

5. Move Robot
6. Pick Product
7. Deliver Product
8. Robot Status

9. Automatic Order Processing
10. Exit

===================================

""")

    choice = input("Enter choice: ")

    # --------------------------------
    # ADD PRODUCT
    # --------------------------------

    if choice == "1":

        product_id = input("Product ID: ")

        name = input("Product Name: ")

        shelf = input("Shelf Location: ")

        quantity = int(input("Quantity: "))

        add_product(
            product_id,
            name,
            shelf,
            quantity
        )

    # --------------------------------
    # VIEW PRODUCTS
    # --------------------------------

    elif choice == "2":

        products = view_products()

        print("\n--- PRODUCTS ---")

        for product in products:
            print(product)

    # --------------------------------
    # CREATE ORDER
    # --------------------------------

    elif choice == "3":

        product_id = input("Product ID: ")

        quantity = int(input("Quantity: "))

        create_order(product_id, quantity)

    # --------------------------------
    # VIEW ORDERS
    # --------------------------------

    elif choice == "4":

        orders = view_orders()

        print("\n--- ORDERS ---")

        for order in orders:
            print(order)

    # --------------------------------
    # MOVE ROBOT
    # --------------------------------

    elif choice == "5":

        x = int(input("Target X Position: "))

        y = int(input("Target Y Position: "))

        robot.move_to(x, y)

    # --------------------------------
    # PICK PRODUCT
    # --------------------------------

    elif choice == "6":

        product_name = input("Product Name: ")

        robot.pick_product(product_name)

    # --------------------------------
    # DELIVER PRODUCT
    # --------------------------------

    elif choice == "7":

        robot.deliver_product()

    # --------------------------------
    # ROBOT STATUS
    # --------------------------------

    elif choice == "8":

        robot.show_status()

    elif choice == "9":

        product_id = input("Enter Product ID: ")

        process_order(robot, product_id)    

    # --------------------------------
    # EXIT SYSTEM
    # --------------------------------

    
    
    elif choice == "10":

        print("\nExiting Smart Warehouse System...")

        break

    else:

        print("❌ Invalid choice")