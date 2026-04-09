import random
import math
from abc import ABC, abstractmethod

# Абстрактный класс
class Shape3D(ABC):

    @abstractmethod
    def surface_area(self):
        pass

    @abstractmethod
    def volume(self):
        pass


# Класс Sphere (сфера)
class Sphere(Shape3D):
    def __init__(self, radius):
        self.radius = radius

    def surface_area(self):
        return 4 * math.pi * self.radius ** 2

    def volume(self):
        return (4/3) * math.pi * self.radius ** 3


# Класс Cylinder (цилиндр)
class Cylinder(Shape3D):
    def __init__(self, radius, height):
        self.radius = radius
        self.height = height

    def surface_area(self):
        return 2 * math.pi * self.radius * (self.radius + self.height)

    def volume(self):
        return math.pi * self.radius ** 2 * self.height


# Класс Cube (куб)
class Cube(Shape3D):
    def __init__(self, side):
        self.side = side

    def surface_area(self):
        return 6 * self.side ** 2

    def volume(self):
        return self.side ** 3


# Генерация случайных фигур
shapes = []

for _ in range(10):
    shape_type = random.choice(['sphere', 'cylinder', 'cube'])

    if shape_type == 'sphere':
        r = random.randint(1, 10)
        shapes.append(Sphere(r))

    elif shape_type == 'cylinder':
        r = random.randint(1, 10)
        h = random.randint(5, 20)
        shapes.append(Cylinder(r, h))

    else:
        a = random.randint(1, 10)
        shapes.append(Cube(a))


# Вывод информации
for shape in shapes:
    print(f"Shape: {shape.__class__.__name__}")
    print(f"Surface Area: {shape.surface_area():.2f}")
    print(f"Volume: {shape.volume():.2f}")
    print("-" * 30)