# Couldn't make it work for step 2

file = open("input.txt")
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

    if len(button) == 1 or "->" in button:
        app_nums.append(button)
    actions.append(button)


def actions_stmt(num: int, action: str):

    if "*" in action:
        # print("mul")
        return mul(num, int(action[1]))
    elif "/" in action:
        # print("div")
        return div(num, int(action[1]))
    elif "->" in action:
        # print("a to b")
        return all_a_to_b(num, int(action[0]), int(action[-1]))
    elif action == "oct":
        # print("oct")
        return to_oct(num)
    if len(action) == 1:
        # print("append")
        return append_to(num, int(action))
    if action == "bksp":
        # print("backspace")
        return backspace(num)


possibilities = []

for num in app_nums:
    possibilities.append(num)


[result.append([num]) for num in possibilities]


first = []

for p in possibilities:
    for action in actions:
        first.append([p, action])


result += first

second = []

for f in first:
    for a in actions:
        tmp = f.copy()
        tmp.append(a)
        second.append(tmp)

second.sort()

result += second

third = []

for s in second:
    for a in actions:
        tmp = s.copy()
        tmp.append(a)
        third.append(tmp)

third.sort()

result += third

fourth = []

for t in third:
    for a in actions:
        tmp = t.copy()
        tmp.append(a)
        fourth.append(tmp)

fourth.sort()

result += fourth

fifth = []

for f in fourth:
    for a in actions:
        tmp = f.copy()
        tmp.append(a)
        fifth.append(tmp)

fourth.sort()

result += fifth

bam = []

i = 0
for instructions in result:
    res = 0
    for ins in instructions:
        res = actions_stmt(res, ins)
        bam.append(res)


bam = list(set(bam))

boom = list(map(lambda x: x if len(str(x)) < 5 else 0, bam))
print(boom)

print(sum(set(boom)))
