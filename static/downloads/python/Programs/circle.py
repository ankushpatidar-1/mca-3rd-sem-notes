import math

class Circle:
    def __init__(self, radius):
        if radius < 0:
            raise ValueError("Radius must be nonnegative")
        self.radius = radius

    def area(self):
        return math.pi * self.radius ** 2

circle = Circle(2)
print(f"Area = {circle.area():.2f}")
