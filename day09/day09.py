# day09.py

def get_input_from_file(filename):
    file = open(filename, "r")
    return file.read().strip()

def up_is_closed(map, x, y):
    # return closed if x-1,y is:
    # outside the map
    # a █, ─, ┘, └
    return (x-1 < 0) or (map[x-1][y] == '█') or (map[x-1][y] == '─')or (map[x-1][y] == '┘') or (map[x-1][y] == '└')

def up_is_open(map, x, y):
    # return open if x-1,y is:
    # a │, ┌, ┐
    return (x-1 >= 0) and ((map[x-1][y] == '│') or (map[x-1][y] == '┌') or (map[x-1][y] == '┐'))

def down_is_closed(map, x, y):
    # return closed if x+1,y is:
    # outside the map
    # a █, ─, ┐, ┌
    return (x+1 >= len(map)) or (map[x+1][y] == '█') or (map[x+1][y] == '─')or (map[x+1][y] == '┐') or (map[x+1][y] == '┌')

def down_is_open(map, x, y):
    # return open if x+1,y is:
    # a │, └, ┘
    return (x+1 < len(map)) and ((map[x+1][y] == '│') or (map[x+1][y] == '└') or (map[x+1][y] == '┘'))

def left_is_closed(map, x, y):
    # return closed if x,y-1 is:
    # outside the map
    # a █, │, ┘, ┐
    return (y-1 < 0) or (map[x][y-1] == '█') or (map[x][y-1] == '│')or (map[x][y-1] == '┘') or (map[x][y-1] == '┐')

def left_is_open(map, x, y):
    # return open if x,y-1 is:
    # a ─, ┌, └
    return (y-1 >= 0) and ((map[x][y-1] == '─') or (map[x][y-1] == '┌') or (map[x][y-1] == '└'))

def right_is_closed(map, x, y):
    # return closed if x,y+1 is:
    # outside the map
    # a █, │, ┌, └
    return (y+1 >= len(map[0])) or (map[x][y+1] == '█') or (map[x][y+1] == '│') or (map[x][y+1] == '┌')or (map[x][y+1] == '└')

def right_is_open(map, x, y):
    # return open if x,y+1 is:
    # a ─, ┐, ┘
    return (y+1 < len(map[0])) and ((map[x][y+1] == '─') or (map[x][y+1] == '┐') or (map[x][y+1] == '┘'))

def connect_open_neighbours(map, x, y):
    # if 2 neighbours are open -> connect them
    # if 2 neighbours are closed -> connect the 2 others
    # else -> DO NOTHING
    if (up_is_closed(map, x, y) and down_is_closed(map, x, y)) or (left_is_open(map, x, y) and right_is_open(map, x, y)):
        # Connect left and right
        map[x][y] = '─'
    elif (left_is_closed(map, x, y) and right_is_closed(map, x, y)) or (up_is_open(map, x, y) and down_is_open(map, x, y)):
        # Connect up and down
        map[x][y] = '│'
    elif (up_is_closed(map, x, y) and right_is_closed(map, x, y)) or (down_is_open(map, x, y) and left_is_open(map, x, y)):
        # Connect left and down
        map[x][y] = '┐'
    elif (down_is_closed(map, x, y) and left_is_closed(map, x, y)) or (up_is_open(map, x, y) and right_is_open(map, x, y)):
        # Connect right and up
        map[x][y] = '└'
    elif (up_is_closed(map, x, y) and left_is_closed(map, x, y)) or (down_is_open(map, x, y) and right_is_open(map, x, y)):
        # Connect right and down
        map[x][y] = '┌'
    elif (down_is_closed(map, x, y) and right_is_closed(map, x, y)) or (up_is_open(map, x, y) and left_is_open(map, x, y)):
        # Connect left and up
        map[x][y] = '┘'

def compute_cost(map):
    # │ takes 2 microseconds to print.
    # ─ takes 3 microseconds to print.
    # ┌ takes 5 microseconds to print.
    # ┐ takes 7 microseconds to print.
    # └ takes 11 microseconds to print.
    # ┘ takes 13 microseconds to print.
    # However, these are only the base print times; to find the actual print time of a tile, you need to multiply the base print time by the tile's position factor. The position factor starts at 1; it goes up by 1 for each tile between this tile and the top edge of the board, and it goes up by 1000 for each tile between this tile and the left edge of the board.
    total_cost = 0
    for x in range(len(map)):
        for y in range(len(map[0])):
            position_factor = 1 + x + (y*1000)
            if map[x][y] == '│':
                # Add 2 microseconds
                total_cost += 2 * position_factor
            elif map[x][y] == '─':
                # Add 3 microseconds
                total_cost += 3 * position_factor
            elif map[x][y] == '┌':
                # Add 5 microseconds
                total_cost += 5 * position_factor
            elif map[x][y] == '┐':
                # Add 7 microseconds
                total_cost += 7 * position_factor
            elif map[x][y] == '└':
                # Add 11 microseconds
                total_cost += 11 * position_factor
            elif map[x][y] == '┘':
                # Add 13 microseconds
                total_cost += 13 * position_factor

    return total_cost


if __name__ == "__main__":
    #-------------------
    # inputs
    #-------------------
    # input_file = "day09/input.txt"
    input_file = "day09/input-small.txt"


    #-------------------
    # part 1
    #-------------------
    # █, ─, ┘, └, │, ┌, ┐
    map = [list(row) for row in get_input_from_file(input_file).splitlines()]
    # ..........
    # .│.┌..│...
    # ..│....─..
    # ...└.┌─..┘
    # └...█...─.
    # .....─...│
    # ..┐█└..│..
    # │.........
    # ..││..─.─.
    # ..........

    # ┌┐┌─.....┐
    # │││┌..│└..
    # ..││┌┘└─..
    # ...└┘┌─..┘
    # └..┐█└..─┐
    # ┌..┘┌─.┌┐│
    # │┌┐█└..│││
    # │││┌...┘└┘
    # ││││..───┐
    # └┘└┘└────┘
    
    # ┌┐┌─┐┌┐┌─┐
    # │││┌┘││└┐│
    # ││││┌┘└─┘│
    # │└┘└┘┌───┘
    # └──┐█└───┐
    # ┌──┘┌─┐┌┐│
    # │┌┐█└┐││││
    # │││┌┐│└┘└┘
    # │││││└───┐
    # └┘└┘└────┘
    
    # completely possible by just looking at every open space and counting how many open/closed neighbours.
    # 2 open neighbours implies 2 closed neighbours
    # 2 closed neighbours implies 2 open neighbours
    # walls and borders count as closed neighbours
    for i in range(50):
        for x in range(len(map)):
            for y in range(len(map[0])):
                if map[x][y] == '.':
                    connect_open_neighbours(map, x, y)
    print("\n".join("".join(row) for row in map))
    
    print(compute_cost(map)) # 1853455


    #-------------------
    # part 2
    #-------------------
