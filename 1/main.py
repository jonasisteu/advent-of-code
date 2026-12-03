from functools import reduce

# part 1

file = open("input.txt")
content = file.read().strip().split("\n")

count = {
}

for number in content:
    if number not in count:
        count[number] = 0
    count[number] += 1

desc_occurences = sorted(count, key=lambda val: count[val], reverse=True)

asc_occurences = desc_occurences[::-1]


top3 = [int(val) for val in desc_occurences[:3]]
bottom3 = [int(val) for val in asc_occurences[:3]]

print(f"top 3 multiplié : {reduce(lambda val, current: current * val, top3)}\nbottom 3 multiplié : {reduce(lambda val, current: current * val, bottom3)}")