# day01.py

def get_occurrences(filename):
    file = open(filename, "r")
    occurrences = {}
    for line in file:
        number = int(line.strip())
        if number in occurrences:
            occurrences[number] += 1
        else:
            occurrences[number] = 1

    return occurrences

def three_most_common_product(occurrences):
    most_common = sorted(occurrences.items(), key=lambda x: x[1], reverse=True)
    answer = 1
    for i in range(3):
        answer *= most_common[i][0]
    return answer

def three_least_common_product(occurrences):
    most_common = sorted(occurrences.items(), key=lambda x: x[1], reverse=False)
    answer = 1
    for i in range(3):
        answer *= most_common[i][0]
    return answer

if __name__ == "__main__":
    # input_file = "day01/input-small.txt"
    input_file = "day01/input.txt"

    occurrences = get_occurrences(input_file)

    print(three_most_common_product(occurrences))
    print(three_least_common_product(occurrences))
