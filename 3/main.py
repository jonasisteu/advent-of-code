import sys

file = open("input.txt")
content = file.read().strip().split("\n")

# On forme la grille
grid = []
for line in content:
    grid.append(list(line))


squares_count = 0


def is_square_complete(x1: int, x2: int, y: int):
    global squares_count
    distance = abs(x2 - x1)

    # en bas à gauche et en bas à droite aussi = "#", alors carré complet
    if (
        y + distance < len(grid)
        and grid[y + distance][x1] == "#"
        and grid[y + distance][x2] == "#"
    ):
        squares_count += 1


def is_rotated_square(x1: int, x2: int, y1: int, y2):
    global squares_count
    xdistance = abs(x2 - x1)
    ydistance = abs(y2 - y1)

    # 3e point : y1+xdistance,x1-ydistance
    # 4e point : y2+xdistance,x2-ydistance

    y3 = y1 + xdistance
    x3 = x1 - ydistance

    y4 = y2 + xdistance
    x4 = x2 - ydistance

    # print(f"1er point : {y1},{x1}")
    # print(f"2e point : {y2},{x2}")
    # print(f"3e point : {y3},{x3}")
    # print(f"4e point : {y4},{x4}")

    if not (
        y3 in range(len(grid))
        and x3 in range(len(grid))
        and y4 in range(len(grid))
        and x4 in range(len(grid))
    ):
        return

    # en bas à gauche et en bas à droite aussi = "#", alors carré complet
    if grid[y3][x3] == "#" and grid[y4][x4] == "#":
        squares_count += 1


# Double boucle pour parcourir la grille
for y in range(len(grid) - 1):
    for x1 in range(len(grid[y]) - 1):
        # Si un point est détecté comme potentiel coin de carré, on vérfie les 4 points adjacents
        if grid[y][x1] == "#":
            for x2 in range(x1 + 1, len(grid[y])):
                if grid[y][x2] == "#":
                    # print(f"x1 : {x1}, x2: {x2}, y: {y}")
                    is_square_complete(x1, x2, y)


if len(sys.argv) > 1 and sys.argv[1] == "--part2":
    # Double boucle pour parcourir la grille
    for y1 in range(len(grid) - 1):
        for x1 in range(len(grid[y]) - 1):
            # 1er point avec x1 et y1 de détecté, on regarde le 2e aux points à droit et en dessous adjacents
            if grid[y1][x1] == "#":
                for y2 in range(y1 + 1, len(grid)):
                    for x2 in range(x1 + 1, len(grid[y])):
                        if grid[y2][x2] == "#":
                            is_rotated_square(x1, x2, y1, y2)

print(squares_count)

# 1er point : y1,x1
# 2e point : y2,x2

# xdistance = abs(x2 - x1)
# ydistance = abs(y2 - y1)

# 3e point : y1+xdistance,x1-ydistance
# 4e point : y2+xdistance,x2-ydistance
