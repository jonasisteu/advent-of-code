import sys


file = open("input.txt")
content = file.read().strip()

WAYPOINT = list("roygbv")

# Liste des points les plus éloignés dans l'ordre décroissants
# pour faire un ordre de priorité de réarrangemetn du programme
FARTHEST_POINTS = list("rvbgyo")

program = content

def sort_program(program: list):
    ordered = []
    for point in FARTHEST_POINTS:
        for instruction in program:
            if instruction == point:
                ordered.append(instruction)

    return ordered

if sys.argv[1] == "--far":
    program = sort_program(program)

# Le robot parcourt un trajet fixe.
# On vérifie la distance qu'il doit parcourir à chaque instruction du programme
# A chaque itération, on retire la première valeur du chemin (qu'on considère avoir parcouru) et on la replace devant (comme s'il tournait en rond)
# Utilisation de modulo pour revenir sur le point de départ (?)

distance = 0

for instruction in program:
    while True:
        # On saute d'un pas dès le début parce qu'on ne vérifie pas le point de départ
        distance += 1
        current_point = WAYPOINT[distance % len(WAYPOINT)]
        if instruction == current_point:
            break
    
print(distance)
