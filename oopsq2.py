#perimeter of circle

import math

class circle:
    def __init__(self, radius):
        self.radius = radius

    def calculateperimeter(self):
        perimeter = 2 * math.pi * self.radius
        return perimeter

radius = float(input("Enter radius: "))

c1 = circle(radius)

print("Perimeter of circle:", c1.calculateperimeter())
