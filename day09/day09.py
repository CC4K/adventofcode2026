# day09.py

def get_input_from_file(filename):
    file = open(filename, "r")
    return file.read().strip()


if __name__ == "__main__":
    #-------------------
    # inputs
    #-------------------
    # input_file = "day09/input.txt"
    input_file = "day09/input-small01.txt"
    # input_file = "day09/input-small02.txt"


    #-------------------
    # part 1
    #-------------------
    # detect corners and set them up with ┌,┐,┘,└
    # detect where 2 neighbours refuse connections -> set a path the the other 2 neighbours
    # detect where 2 neighbours want to connect -> set a path to the other 2 neighbours
    
    # detect corners:
    # 1. obviously corners of the map
    # 2. where the initial map has 2/3/4 neighbours and there is obviously a corner
    map = get_input_from_file(input_file)
    print(map)



    #-------------------
    # part 2
    #-------------------
