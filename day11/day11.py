# day11.py


def get_input_from_file(filename):
    file = open(filename, "r")
    return file.read().strip()


def run_instructions(instructions: str, initial_acc: int):
    acc = initial_acc
    # run instructions on acc
    for instruction in instructions:
        # check for if condition
        if "if" in instruction:
            parts = instruction.split(" if ")
            condition = parts[1] # acc < 460
            if eval(condition):
                operation = parts[0] # acc = acc + 48
                expression = operation.split("=")[1].strip() # acc + 48
                acc = eval(expression.replace("acc", str(acc)))
        else:
            operation = instruction # acc = acc + 513
            expression = operation.split("=")[1].strip() # acc + 513
            acc = eval(expression.replace("acc", str(acc)))
    return acc


if __name__ == "__main__":
    #-------------------
    # inputs
    #-------------------
    # input_file = "day11/input.txt"
    input_file = "day11/input-small.txt"


    #-------------------
    # part 1
    #-------------------
    instructions = get_input_from_file(input_file).splitlines()
    # acc = acc + 48 if acc < 460
    # acc = 1538 - acc
    # acc = 2109 - acc if acc > 1055
    # acc = acc + 513
    # acc = acc + -8 if acc > 1554
    # acc = 3937 - acc
    # acc = 4773 - acc if acc > 2385
    # acc = acc + 1 if acc > 2380
    # acc = 4765 - acc if acc < 2382
    # acc = acc + -1 if acc < 2384
    # acc = 4769 - acc if acc < 2385
    # acc = acc + -359

    acc = run_instructions(instructions, 2026)
    print(f"acc = {acc}") # acc = 3545


    #-------------------
    # part 2
    #-------------------
    # WTF it's harder than it looks since there are exponential branchings

