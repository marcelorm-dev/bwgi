from src.vector import Vector
from src.circle import Circle

v = Vector(9, 2, 6)
print(v.magnitude)
print(v.magnitude)
v.color = "red"
print(v.magnitude)
v.y = 18
print(v.magnitude)
print(v.magnitude)


c = Circle()
print(c.diameter)
c.diameter = 3
print(c.radius)
del c.diameter
print(c.radius)


help(Circle)
