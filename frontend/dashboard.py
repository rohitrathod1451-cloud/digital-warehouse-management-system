import tkinter as tk
from tkinter import messagebox

from backend.inventory import *
from backend.orders import *
from backend.robot import *

# Create robot
robot = Robot("Robo_1")


# Main Window
root = tk.Tk()

root.title("Smart Warehouse Dashboard")

root.geometry("700x500")


# Title
title = tk.Label(
    root,
    text="SMART WAREHOUSE SYSTEM",
    font=("Arial", 20, "bold")
)

title.pack(pady=10)


# -------------------------
# PRODUCT SECTION
# -------------------------

product_frame = tk.Frame(root)

product_frame.pack(pady=10)

tk.Label(product_frame, text="Product ID").grid(row=0, column=0)
tk.Label(product_frame, text="Name").grid(row=0, column=1)
tk.Label(product_frame, text="Shelf").grid(row=0, column=2)
tk.Label(product_frame, text="Quantity").grid(row=0, column=3)

product_id_entry = tk.Entry(product_frame)
name_entry = tk.Entry(product_frame)
shelf_entry = tk.Entry(product_frame)
quantity_entry = tk.Entry(product_frame)

product_id_entry.grid(row=1, column=0)
name_entry.grid(row=1, column=1)
shelf_entry.grid(row=1, column=2)
quantity_entry.grid(row=1, column=3)


# Add Product Function
def add_product_gui():

    product_id = product_id_entry.get()
    name = name_entry.get()
    shelf = shelf_entry.get()
    quantity = quantity_entry.get()

    if not product_id or not name:
        messagebox.showerror("Error", "Fill all fields")
        return

    add_product(
        product_id,
        name,
        shelf,
        int(quantity)
    )

    messagebox.showinfo("Success", "Product Added")


# Add Button
add_button = tk.Button(
    root,
    text="Add Product",
    command=add_product_gui
)

add_button.pack(pady=5)


# -------------------------
# VIEW PRODUCTS
# -------------------------

product_list = tk.Text(root, height=10, width=80)

product_list.pack(pady=10)


def refresh_products():

    product_list.delete(1.0, tk.END)

    products = view_products()

    for product in products:
        product_list.insert(tk.END, f"{product}\n")


refresh_button = tk.Button(
    root,
    text="Refresh Products",
    command=refresh_products
)

refresh_button.pack()


# -------------------------
# ROBOT SECTION
# -------------------------

robot_status_label = tk.Label(
    root,
    text="Robot Status: IDLE",
    font=("Arial", 12)
)

robot_status_label.pack(pady=10)


def move_robot():

    robot.move_to(2, 2)

    robot_status_label.config(
        text=f"Robot Position: {robot.position}"
    )


move_button = tk.Button(
    root,
    text="Move Robot",
    command=move_robot
)

move_button.pack(pady=5)


# -------------------------
# ORDER SECTION
# -------------------------

def create_order_gui():

    product_id = product_id_entry.get()

    quantity = quantity_entry.get()

    create_order(product_id, int(quantity))

    messagebox.showinfo("Success", "Order Created")


order_button = tk.Button(
    root,
    text="Create Order",
    command=create_order_gui
)

order_button.pack(pady=5)


# Run GUI
root.mainloop()