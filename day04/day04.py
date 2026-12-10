# day04.py

def get_input_from_file(filename):
    file = open(filename, "r")
    return file.read().strip()


def matches_period(barcode, period):
    # check if repeating pattern of length period can match barcode
    slots = {}

    for index, char in enumerate(barcode):
        if char == "?":
            continue

        position = index % period
        if position in slots and slots[position] != char:
            return False

        slots[position] = char

    return True


def shortest_repeat_length(barcode):
    for period_length in range(1, len(barcode)+1):
        if matches_period(barcode, period_length):
            return period_length

    return len(barcode)


if __name__ == "__main__":
    #-------------------
    # inputs
    #-------------------
    # input_file = "day04/input.txt"
    input_file = "day04/input-small-01.txt"
    # input_file = "day04/input-small-02.txt"


    #-------------------
    # part 1
    #-------------------
    # colors: r, g, b, v, o, y, ?
    
    # rgbrgbrgbr    => smallest repeat of size 3 'rgb'
    # ?rv           => smallest repeat of size 2 'vr'
    # o??v???y      => smallest repeat of size 5 'ovyvo'
    # ??bg?v??      => smallest repeat of size 4 'bvbg'
    # ??b?????      => smallest repeat of size 1 'b'
    # ???           => smallest repeat of size 1 'r'
    
    # 3 + 2 + 5 + 4 + 1 + 1 = 16
    
    barcode = get_input_from_file(input_file).splitlines()
    total_instructions = 0

    for barcode in barcode:
        # print(f"\n{barcode}")
        total_instructions += shortest_repeat_length(barcode)
    
    # print(f"\n{total_instructions}")


    #-------------------
    # part 2
    #-------------------
    barcode = get_input_from_file(input_file).replace("\n", "")
    
    total_instructions = 0

    print(barcode)
    total_instructions += shortest_repeat_length(barcode)
    
    print(f"\n{total_instructions}")
