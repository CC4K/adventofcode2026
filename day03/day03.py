# day03.py

def get_input_from_file(filename):
    file = open(filename, "r")
    return file.read().strip()


def count_grid_aligned_squares(map):
    # '#' are points for square corners, '.' are empty spaces
    # 1. look for '#' in current line
    # 2. look for existing '#' in [row][col+1], [row+1][col], [row+1][col+1]
    # ...look for existing '#' in [row][col+2], [row+2][col], [row+2][col+2]
    # until the last line where there is no need to even check
    squares = 0
    
    n_rows = len(map.splitlines())
    n_cols = len(map.splitlines()[0])
    
    def has_tree(row, col):
        return (
            (0 <= row < n_rows) and
            (0 <= col < n_cols) and
            (map.splitlines()[row][col] == '#')
        )

    for row in range(n_rows-1):
        for col in range(n_cols-1):
            if has_tree(row, col):
                # check for square corners
                for size in range(1, min(n_rows - row, n_cols - col)):
                    # print("Checking square of size "+str(size)+" at ["+str(row)+"]["+str(col)+"]")
                    if (
                        has_tree(row, col + size) and
                        has_tree(row + size, col) and
                        has_tree(row + size, col + size)
                        ):
                        squares += 1
                        print("Found square of size "+str(size)+" at ["+str(row)+"]["+str(col)+"]")

    return squares


if __name__ == "__main__":
    #-------------------
    # inputs
    #-------------------
    # input_file = "day03/input.txt"
    input_file = "day03/input-small-01.txt" # 5 squares


    #-------------------
    # part 1
    #-------------------
    print(count_grid_aligned_squares(get_input_from_file(input_file)))
