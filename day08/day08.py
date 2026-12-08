# day08.py

def get_input_from_file(filename):
    file = open(filename, "r")
    return file.read().strip()


if __name__ == "__main__":
    #-------------------
    # inputs
    #-------------------
    # input_file = "day08/input.txt"
    input_file = "day08/input-small.txt"


    #-------------------
    # part 1
    #-------------------
    params = get_input_from_file(input_file).splitlines()
    seed = params[0].split(": ")[1]
    password_start = int(params[1].split(": ")[1])
    password_length = int(params[2].split(": ")[1])
    
    # take the seed as a starting point
    # at step N, append the Nth character in reverse order to the password
    # e.g. abcde -> abcdea -> abcdeacb -> abcdeacbedc
    #             1 ^    v  2  ^^   vv  3   ^^^   vvv
    # continue until the password is of the specified length
    # password starts at specified index
    
    x1 = 0
    x2 = 1
    while len(seed) < password_start + password_length:
        to_append = seed[x1:x2]
        # print(f"to_append: {to_append}")
        x1 += 1 # 1, 2, 3, 4
        x2 += 2 # 1, 3, 5, 7, 9
        # append in reverse order
        seed = seed + to_append[::-1]
        print(f"seed: {seed}")
    print(f"password: {seed[password_start-1:password_start-1 + password_length]}")


    #-------------------
    # part 2
    #-------------------

    # abcdeacbedccaedebcaecdebcaaccdebcdeaccdebbedeaccdeacbedeaccdceacbedeacc
    # Well I don't really see a pattern
    # BRUTE FORCE TIME HAHAHAHAHAHA
    
    x1 = 0
    x2 = 1
    while len(seed) < (password_start + 100000000000000) + password_length:
        to_append = seed[x1:x2]
        # print(f"to_append: {to_append}")
        x1 += 1 # 1, 2, 3, 4
        x2 += 2 # 1, 3, 5, 7, 9
        # append in reverse order
        seed = seed + to_append[::-1]
        # print(f"seed: {seed}")
    print(f"password: {seed[(password_start+100000000000000)-1:(password_start+100000000000000)-1 + password_length]}")

    # it's taking years
    # I give up (╯°□°）╯︵ ┻━┻
