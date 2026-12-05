def swap(a, b):
    return b, a

x = 10
y = 20
print("Before:", x, y)
x, y = swap(x, y)
print("After:", x, y)
