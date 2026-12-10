# day10.py

from numpy import inf
import heapq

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
    # mazes = parse_mazes(map)
    mazes_by_region = parse_mazes(map)

    mult = 1
    for region_number, mazes in mazes_by_region.items():
        total = 0
        for maze_index, maze in enumerate(mazes, start=1):
            distance = dijkstra(maze)
            print(f"Maze {maze_index}: {distance}")
            if distance is not None:
                total += distance
        print(f"Total for region {region_number}: {total}")
        mult *= total

    print(f"Mult: {mult}")


    #-------------------
    # part 2
    #-------------------
    # same but now all robots move in the same direction at once until they are all in the shelter at the same time
    # A* algorithm ?
