# day07.py

def get_input_from_file(filename):
    file = open(filename, "r")
    return file.read().strip()


def recursive_search(target, locations):
    for location in locations:
        split = location.split(" ") # SHOVEL | is | between | F | and | C
        if split[0] == target:
            # SHOVEL is at <x,y>
            if split[2] == "at":
                x, y = split[3].split(",")
                return (int(x), int(y))
            # SHOVEL is between <name1> and <name2>
            elif split[2] == "between":
                # look for the two locations
                target1_location = recursive_search(split[3], locations)
                target2_location = recursive_search(split[5], locations)
                # look exactly halfway between the two locations
                x1, y1 = target1_location
                x2, y2 = target2_location
                x = (int(x1) + int(x2)) // 2
                y = (int(y1) + int(y2)) // 2
                return (x, y)
            # SHOVEL is +<x>,-<y> from <name1>
            elif split[3] == "from":
                target_location = recursive_search(split[4], locations)
                x1, y1 = target_location
                x_offset = int(split[2].split(",")[0])
                y_offset = int(split[2].split(",")[1])
                x = int(x1) + x_offset
                y = int(y1) + y_offset
                return (x, y)
    return (-1, -1) # not found


if __name__ == "__main__":
    #-------------------
    # inputs
    #-------------------
    input_file = "day07/input.txt"
    # input_file = "day07/input-small.txt"


    #-------------------
    # part 1
    #-------------------
    locations = get_input_from_file(input_file).splitlines()
    # A is at 10606,13707
    # B is +17,-161 from A
    # C is -91,+60 from D
    # E is at 10379,13888
    # G is +0,-0 from H
    # SHOVEL is between F and C
    # F is at 9960,13817
    # D is between E and B

    shovel_location = recursive_search("SHOVEL", locations)
    print(f"Shovel is at {shovel_location}")


    #-------------------
    # part 2
    #-------------------
    # some kind of unsolvable equation since there is not enough data in the input to find X