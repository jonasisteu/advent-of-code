file = open("test.txt")
content = file.read().strip().split(" ")

def append_to(num: int, a: int):
    if num == 0:
        return a

    num = str(num)
    num += str(a)

    return int(num)


def mul(num: int, a: int):
    return num * a


def div(num: int, a: int):
    return num // a


def all_a_to_b(num: int, a: int, b: int):
    new_num = ""

    for digit in str(num):
        if digit == str(a):
            new_num += str(b)
        else:
            new_num += digit

    return int(new_num)


def to_oct(num: int):
    return int(oct(num)[2:])


def backspace(num: int):
    num = str(num)[:-1]
    if num == "":
        num = 0
    num = int(num)

    return num


app_nums = []
actions = []

result = []


for button in content:
    button = button[1:-1]

    if len(button) == 1:
        app_nums.append(int(button))
    actions.append(button)

# print(app_nums, actions)

is_second_round = False

def actions_stmt(action: str, num: int):
    global is_second_round

    if "*" in action:
        return mul(num, int(action[1]))
    elif "/" in action:
        return div(num, int(action[1]))
    elif "->" in action:
        return all_a_to_b(num, int(action[0]), int(action[-1]))
    elif action == "oct":
        return to_oct(num)
    if len(action) == 1:
        return append_to(num, int(action))
    if action == "bksp":
        return backspace(num)

possibilities = []

for num in app_nums: possibilities.append([num]) 

result = possibilities

first = []
for action in actions:
    for p in possibilities:
        first.append([p, action])

first.sort()

result += first

second = []

for f in first:
    for a in actions:
        f.append(a)
        second.append(f)

result += second

bam = []

print(result)


for instructions in result:
    if len(instructions) > 1:
        for i in instructions:
            bam.append(actions_stmt(i, i[0]))

print(bam[0:1])