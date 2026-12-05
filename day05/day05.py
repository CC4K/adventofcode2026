# day05.py

def get_input_from_file(filename):
    file = open(filename, "r")
    return file.read().strip()


if __name__ == "__main__":
    # input_file = "day05/input.txt"
    
    #-------------------
    # part 1
    #-------------------
    input_file = "day05/input-small.txt"
    buttons = get_input_from_file(input_file).split(' ')
    
    # to find all possible number combinations made by every combination of
    # the available buttons pressed max 3 times, we run a DFS and keep track of:
    # 1. current computed number
    # 2. buttons pressed so far
    
    # [9] [*9] [/2] [1->9] [oct] [bksp]
    #
    # 0: (no buttons pushed) v
    # 1: [9][oct][bksp] v
    # 2: [9][/2][/2] v
    # 4: [9][/2] v
    # 5: [9][oct][/2] v
    # 8: [9][*9][bksp] v
    # 9: [9] v
    # 11: [9][oct] v
    # 13: [9][oct][oct] v
    # 36: [9][/2][*9] v
    # 40: [9][*9][/2] v
    # 49: [9][9][/2]
    # 81: [9][*9]
    # 89: [9][*9][1->9] v
    # 99: [9][9] v
    # 119: [9][oct][9]
    # 121: [9][*9][oct] v
    # 143: [9][9][oct]
    # 729: [9][*9][*9] v
    # 819: [9][*9][9]
    # 891: [9][9][*9]
    # 999: [9][9][9]
    
    # and the sum of all obtainable numbers: 4268

    def dfs(current_number, buttons_pressed):
        # base case: 3 buttons have already been pressed
        if len(buttons_pressed) == 3:
            return {current_number}

        obtainable_numbers = set()

        for button in buttons:
            # [*x]
            if button.startswith("[*"):
                multiplier = int(button[2:-1])
                new_number = current_number * multiplier
                # print(f"[*{multiplier}]: {current_number} * {multiplier} = {new_number}")
            # [/x]
            elif button.startswith("[/"):
                divisor = int(button[2:-1])
                new_number = current_number // divisor
                # print(f"[/{divisor}]: {current_number} // {divisor} = {new_number}")
            # [x->y]
            elif button.startswith("[") and "->" in button:
                # replace all x with y in the current number
                new_number = int(str(current_number).replace(button[1:-1].split("->")[0], button[1:-1].split("->")[1]))
                # print(f"[{button[1:-1]}]: {current_number} -> {new_number}")
            # [oct]
            elif button == "[oct]":
                new_number = int(oct(current_number)[2:])
                # print(f"[oct]: {current_number} -> {new_number}")
            # [bksp]
            elif button == "[bksp]":
                new_number = current_number // 10
                # print(f"[bksp]: {current_number} -> {new_number}")
            # [x]
            else: # append a digit to the current number
                new_number = int(str(current_number) + button[1:-1])
                # print(f"[{button[1:-1]}]: {current_number} -> {new_number}")

            obtainable_numbers.update(dfs(new_number, buttons_pressed + [button]))

        return obtainable_numbers

    obtainable_numbers = dfs(current_number=0, buttons_pressed=[])
    print(sorted(obtainable_numbers))
    print(sum(obtainable_numbers))


    #-------------------
    # part 2
    #-------------------
    # no more limit to 3 button presses
    # obtainable numbers are strictly limited to 4 digits (this specific button can not be pressed
    # for this computed number if it makes it too big)
