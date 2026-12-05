import math

def distance(x1, y1, x2, y2):
    dx = x2 - x1
    dy = y2 - y1
    return math.sqrt(dx ** 2 + dy ** 2)

x1, y1 = 0, 0
x2, y2 = 3, 4
result = distance(x1, y1, x2, y2)
print("Distance =", result)
