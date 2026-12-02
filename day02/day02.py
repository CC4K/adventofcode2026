# day02.py

def get_input_from_file(filename):
    file = open(filename, "r")
    return file.read().strip()


vals = {'r': 1, 'o': 2, 'y': 3, 'g': 4, 'b': 5, 'v': 6}

def dist(a, b):
    # idea attribute value to each color so it is just a matter of substracting difference ?
    # r -> o = 1
    # r -> y = 2
    # r -> g = 3
    # r -> b = 4
    # r -> v = 5
    # r -> r = 6
    # roygbv roygbv roygbv roygbv roygbv roygbv roygbv roygbv

    if vals[b] <= vals[a]: # next block of colors
        # print(str(vals[b])+" <= "+str(vals[a]))
        difference = 6 + (vals[b] - vals[a])
        # print(a+" -> "+b+" = "+str(difference))
        return difference

    elif vals[b] > vals[a]:
        # print(str(vals[b])+" > "+str(vals[a]))
        difference = vals[b] - vals[a]
        # print(a+" -> "+b+" = "+str(difference))
        return difference

def total_dist(waypoints, start):
    total_distance = dist(start, waypoints[0])
    for i in range(len(waypoints) - 1):
        total_distance += dist(waypoints[i], waypoints[i + 1])
    return total_distance


def reorder(waypoints, start):
    # always take the "longest jump"
    # first the same waypoint starting with the start value then the one below, then below...
    ordered = start * waypoints.count(start)

    other_colours = [colour for colour in vals if colour != start and colour in waypoints] # colours that aren't start
    print("colours = "+str(other_colours))
    other_colours.sort(key=lambda color: dist(start, color), reverse=True) # sort from longest distance to shortest

    for colour in other_colours:
        ordered += colour * waypoints.count(colour)

    return ordered


if __name__ == "__main__":
    input_file = "day02/input.txt"
    input = get_input_from_file(input_file)
    
    #-------------------
    # part 1
    #-------------------
    start_color = 'r'
    # input = "obbvb" # 16
    # input = "roygbv" # 11
    # input = "vbgyor" # 30
    # input = "vvvvvv" # 35
    
    # print(total_dist(input, start_color))
    
    #-------------------
    # part 2
    #-------------------
    start_color = 'r'
    # input = "rybryb" # rrbbyy, 32
    # input = "vrvbvg" # rvvvbg, 33
    # input = "groovyyoyo" # rvgyyyoooo, 55
    # input = "roygbvroygbvroygbv" # rrrvvvbbbgggyyyooo, 103
    
    print(total_dist(reorder(input, start_color), start_color))

