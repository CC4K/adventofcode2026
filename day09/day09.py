# day09.py

def get_input_from_file(filename):
    file = open(filename, "r")
    return file.read().strip()


if __name__ == "__main__":
    #-------------------
    # inputs
    #-------------------
    # input_file = "day09/input.txt"
    input_file = "day09/input-small.txt"


    #-------------------
    # part 1
    #-------------------
    map = get_input_from_file(input_file)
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
    
    # completely possible by just looking at every open space and counting how many open/closed neighbours.
    # 2 open neighbours implies 2 closed neighbours
    # 2 closed neighbours implies 2 open neighbours
    # walls and borders count as closed neighbours
    print(map)
    # TODO


    #-------------------
    # part 2
    #-------------------
