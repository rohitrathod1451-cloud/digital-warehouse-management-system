import heapq


# A* Pathfinding Algorithm
def astar(grid, start, goal):

    rows = len(grid)
    cols = len(grid[0])

    # Directions: up, down, left, right
    directions = [
        (-1, 0),
        (1, 0),
        (0, -1),
        (0, 1)
    ]

    # Heuristic function (Manhattan distance)
    def heuristic(a, b):

        return abs(a[0] - b[0]) + abs(a[1] - b[1])

    # Priority queue
    open_set = []

    heapq.heappush(open_set, (0, start))

    came_from = {}

    g_score = {start: 0}

    f_score = {start: heuristic(start, goal)}

    while open_set:

        current = heapq.heappop(open_set)[1]

        # Goal reached
        if current == goal:

            path = []

            while current in came_from:

                path.append(current)
                current = came_from[current]

            path.append(start)

            path.reverse()

            return path

        # Check neighbors
        for direction in directions:

            neighbor = (
                current[0] + direction[0],
                current[1] + direction[1]
            )

            row, col = neighbor

            # Check boundaries
            if row < 0 or row >= rows:
                continue

            if col < 0 or col >= cols:
                continue

            # Check obstacle
            if grid[row][col] == 1:
                continue

            tentative_g_score = g_score[current] + 1

            if neighbor not in g_score or tentative_g_score < g_score[neighbor]:

                came_from[neighbor] = current

                g_score[neighbor] = tentative_g_score

                f_score[neighbor] = (
                    tentative_g_score +
                    heuristic(neighbor, goal)
                )

                heapq.heappush(
                    open_set,
                    (f_score[neighbor], neighbor)
                )

    # No path found
    return None