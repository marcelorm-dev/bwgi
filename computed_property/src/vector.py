from math import sqrt
from src.decorators import computed_property


class Vector:
    def __init__(self, x, y, z, color=None):
        self.x, self.y, self.z = x, y, z
        self.color = color

    @computed_property("x", "y", "z")
    def magnitude(self):
        print("computing magnitude")
        return sqrt(self.x**2 + self.y**2 + self.z**2)
