import pygame
import sys

# Initialize pygame
pygame.init()

# Window settings
WIDTH = 600
HEIGHT = 600

ROWS = 10
COLS = 10

CELL_SIZE = WIDTH // COLS

screen = pygame.display.set_mode((WIDTH, HEIGHT))

pygame.display.set_caption("Smart Warehouse Simulation")

# Colors
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
BLUE = (0, 0, 255)
RED = (255, 0, 0)
GREEN = (0, 255, 0)
GRAY = (200, 200, 200)

# Warehouse grid
# 0 = empty
# 1 = obstacle
# 2 = shelf

warehouse_grid = [

    [0,0,0,0,0,0,0,0,0,0],
    [0,2,2,0,0,0,2,2,0,0],
    [0,0,0,0,1,0,0,0,0,0],
    [0,0,1,0,1,0,0,1,0,0],
    [0,0,1,0,0,0,0,1,0,0],
    [0,0,0,0,2,2,0,0,0,0],
    [0,1,1,0,0,0,0,1,1,0],
    [0,0,0,0,0,0,0,0,0,0],
    [0,2,0,0,1,0,0,2,0,0],
    [0,0,0,0,0,0,0,0,0,0]

]

# Robot position
robot_position = [0, 0]


# Draw grid
def draw_grid():

    for row in range(ROWS):

        for col in range(COLS):

            x = col * CELL_SIZE
            y = row * CELL_SIZE

            rect = pygame.Rect(
                x,
                y,
                CELL_SIZE,
                CELL_SIZE
            )

            value = warehouse_grid[row][col]

            # Empty
            if value == 0:
                pygame.draw.rect(screen, WHITE, rect)

            # Obstacle
            elif value == 1:
                pygame.draw.rect(screen, BLACK, rect)

            # Shelf
            elif value == 2:
                pygame.draw.rect(screen, BLUE, rect)

            pygame.draw.rect(screen, GRAY, rect, 1)

    # Draw robot
    robot_x = robot_position[1] * CELL_SIZE
    robot_y = robot_position[0] * CELL_SIZE

    pygame.draw.rect(
        screen,
        RED,
        (
            robot_x,
            robot_y,
            CELL_SIZE,
            CELL_SIZE
        )
    )


# Move robot with keyboard
def move_robot(key):

    row, col = robot_position

    if key == pygame.K_UP:
        new_row = row - 1
        new_col = col

    elif key == pygame.K_DOWN:
        new_row = row + 1
        new_col = col

    elif key == pygame.K_LEFT:
        new_row = row
        new_col = col - 1

    elif key == pygame.K_RIGHT:
        new_row = row
        new_col = col + 1

    else:
        return

    # Boundary check
    if (
        0 <= new_row < ROWS and
        0 <= new_col < COLS
    ):

        # Obstacle check
        if warehouse_grid[new_row][new_col] != 1:

            robot_position[0] = new_row
            robot_position[1] = new_col


# Main loop
while True:

    screen.fill(WHITE)

    draw_grid()

    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

        if event.type == pygame.KEYDOWN:
            move_robot(event.key)

    pygame.display.update()
