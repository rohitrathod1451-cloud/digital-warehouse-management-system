from backend.inventory import *
from backend.orders import *
from backend.pathfinding import astar


# Shelf coordinate mapping
SHELF_COORDINATES = {

    "A1": (1, 1),
    "A2": (1, 2),

    "B1": (3, 1),
    "B2": (3, 2),

    "C1": (5, 1),
    "C2": (5, 2)

}


# Warehouse grid
warehouse_grid = [

    [0,0,0,0,0,0],
    [0,0,0,1,0,0],
    [0,1,0,1,0,0],
    [0,1,0,0,0,0],
    [0,0,0,1,1,0],
    [0,0,0,0,0,0]

]


# Automatic order processing
def process_order(robot, product_id):

    # Find product
    product = search_product(product_id)

    if product is None:

        print("❌ Product not found")
        return

    product_id = product[0]
    product_name = product[1]
    shelf = product[2]

    print(f"\n📦 Product Found: {product_name}")
    print(f"📍 Shelf Location: {shelf}")

    # Shelf coordinates
    target = SHELF_COORDINATES.get(shelf)

    if target is None:

        print("❌ Shelf coordinates not found")
        return

    # Robot start position
    start = tuple(robot.position)

    # Find shortest path
    path = astar(
        warehouse_grid,
        start,
        target
    )

    if path is None:

        print("❌ No path found")
        return

    print("\n✅ Path Found:")
    print(path)

    # Move robot automatically
    for step in path[1:]:

        robot.move_to(step[0], step[1])

    # Pick product
    robot.pick_product(product_name)

    # Delivery station
    delivery_station = (0, 0)

    print("\n🚚 Delivering product...")

    delivery_path = astar(
        warehouse_grid,
        tuple(robot.position),
        delivery_station
    )

    for step in delivery_path[1:]:

        robot.move_to(step[0], step[1])

    robot.deliver_product()

    print("\n✅ Order Completed")