# Doesn't work

file = open("test.txt")
content = file.read().strip().split("\n")

cost = 0

COLORS = list("roygbv")

for line in content:
    used_letters = []
    for letter in line:
        if letter in COLORS: used_letters.append(letter)

    if len(set(used_letters)) <= 1:
        cost += 1
        continue

    rng = 3

    reference = line[0:rng]
    for i in range(0,len(line),rng):
        
        


# palindrome (cas ovyvo)
# lettre solo (remplissage de la même lettre)
# que la même lettre (remplir avec une lettre)
# 2 lettres collées répéter le même pattern
# 2 lettes espacées

# print(cost)




# Utiliser dans l'ordre toutes les lettres pré utilisées