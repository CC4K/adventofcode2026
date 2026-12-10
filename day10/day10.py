# day10.py

from numpy import inf
import heapq
from collections import deque

def parse_mazes(map: str):
    regions = []
    region = []

    for line in map.splitlines():
        line = line.strip()
        if line:
            region.append(line)
        elif region:
            regions.append(region)
            region = []

    if region:
        regions.append(region)

    mazes_by_region = {}

    for region_number, rows in enumerate(regions, start=1):
        robots = [c for c, char in enumerate(rows[1]) if char == '@']
        shelters = [c for c, char in enumerate(rows[-2]) if char == 'S']

        if len(robots) != len(shelters):
            raise ValueError(f"Map block {region_number}: {len(robots)} robots but {len(shelters)} shelters")

        region_mazes = []
        for start_col, goal_col in zip(robots, shelters):
            left = start_col - 1
            right = goal_col + 2
            region_mazes.append([row[left:right] for row in rows])

        mazes_by_region[region_number] = region_mazes

    return mazes_by_region


def dijkstra(maze):
    height = len(maze)
    width = len(maze[0])

    start = None
    target = None

    for r, row in enumerate(maze):
        for c, char in enumerate(row):
            if char == '@':
                start = (r, c)
            elif char == 'S':
                target = (r, c)

    dist_to = [[inf] * width for _ in range(height)]
    dist_to[start[0]][start[1]] = 0
    frontier = [(0, start[0], start[1])]

    while frontier:
        distance, r, c = heapq.heappop(frontier)

        if distance != dist_to[r][c]:
            continue
        if (r, c) == target:
            return distance

        # look in cardinal directions
        for delta_row, delta_col in ((-1, 0), (1, 0), (0, -1), (0, 1)):
            new_row, new_col = r + delta_row, c + delta_col

            if (0 <= new_row < height and 0 <= new_col < width and maze[new_row][new_col] != '#'):
                new_distance = distance + 1
                if new_distance < dist_to[new_row][new_col]:
                    dist_to[new_row][new_col] = new_distance
                    heapq.heappush(frontier, (new_distance, new_row, new_col))

    return None  # RIP


def get_input_from_file(filename):
    file = open(filename, "r")
    return file.read().strip()


def find_marker(maze, marker):
    positions = [(r, c) for r, row in enumerate(maze) for c, char in enumerate(row) if char == marker]
    return positions[0]

def distances_from_target(maze, target):
    """Shortest individual distances to target, used as A* lower bounds."""
    height = len(maze)
    width = len(maze[0])
    distances = {target: 0}
    queue = deque([target])

    while queue:
        r, c = queue.popleft()

        for dr, dc in ((-1, 0), (1, 0), (0, -1), (0, 1)):
            nr, nc = r + dr, c + dc
            position = (nr, nc)

            if (0 <= nr < height and 0 <= nc < width and maze[nr][nc] != '#' and position not in distances):
                distances[position] = distances[(r, c)] + 1
                queue.append(position)

    return distances


def a_star_region(mazes):
    directions = (("up", -1, 0), ("down", 1, 0), ("left", 0, -1), ("right", 0, 1))

    starts = tuple(find_marker(maze, '@') for maze in mazes)
    targets = tuple(find_marker(maze, 'S') for maze in mazes)
    target_distances = [distances_from_target(maze, target) for maze, target in zip(mazes, targets)]

    def heuristic(state):
        distances = [target_distances[i].get(position) for i, position in enumerate(state)]
        if any(distance is None for distance in distances):
            return None
        # the robots move in parallel -> use the furthest distance
        return max(distances, default=0)

    start_h = heuristic(starts)
    if start_h is None:
        return None

    frontier = [(start_h, 0, starts)]
    best_g = {starts: 0}
    came_from = {}

    while frontier:
        _, steps, state = heapq.heappop(frontier)

        if steps != best_g.get(state):
            continue

        if state == targets:
            route = []
            while state != starts:
                previous, action = came_from[state]
                route.append(action)
                state = previous
            route.reverse()
            return len(route), route

        for action, delta_row, delta_col in directions:
            next_positions = []

            for maze, (r, c) in zip(mazes, state):
                new_row, new_col = r + delta_row, c + delta_col

                if (0 <= new_row < len(maze) and 0 <= new_col < len(maze[0]) and maze[new_row][new_col] != '#'):
                    next_positions.append((new_row, new_col))
                else:
                    next_positions.append((r, c))

            next_state = tuple(next_positions)
            if next_state == state:
                continue

            next_steps = steps + 1
            if next_steps >= best_g.get(next_state, float("inf")):
                continue

            estimate = heuristic(next_state)
            if estimate is None:
                continue

            best_g[next_state] = next_steps
            came_from[next_state] = (state, action)
            heapq.heappush(frontier, (next_steps + estimate, next_steps, next_state))

    return None


if __name__ == "__main__":
    #-------------------
    # inputs
    #-------------------
    # input_file = "day10/input.txt"
    input_file = "day10/input-small.txt"


    #-------------------
    # part 1
    #-------------------
    ###################
    #@#...#@....#@....#
    #.#.#.#.###.#.#####
    #...#.#.#.#.#.#...#
    #.#####.#.#.#.#.#.#
    #....S#...#S#...#S#
    ###################
    # find shortest path from @ to S for each @

    map = get_input_from_file(input_file)
    mazes_by_region = parse_mazes(map)

    mult = 1
    for region_number, mazes in mazes_by_region.items():
        total = 0
        for maze_index, maze in enumerate(mazes, start=1):
            distance = dijkstra(maze)
            # print(f"Maze {maze_index}: {distance}")
            if distance is not None:
                total += distance
        print(f"Region {region_number}: {total}")
        mult *= total

    print(f"Mult: {mult}")


    #-------------------
    # part 2
    #-------------------
    print("="*20)
    print("part 2")
    print("="*20)
    # same but now all robots move in the same direction at once until they are all in the shelter at the same time
    # A* algorithm
    
    mult = 1
    for region_number, mazes in mazes_by_region.items():
        result = a_star_region(mazes)

        if result is None:
            print(f"Region {region_number}: NOPE")
        else:
            steps, route = result
            print(f"Region {region_number}: {steps}")
            # print(" ".join(route))
            mult *= steps

    print(f"Mult: {mult}")

