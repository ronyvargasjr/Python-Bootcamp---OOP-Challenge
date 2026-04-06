import math

#Homework Guide: https://github.com/Pierian-Data/Complete-Python-3-Bootcamp/blob/master/05-Object%20Oriented%20Programming/02-Object%20Oriented%20Programming%20Homework.ipynb
class Line():
    def __init__(self, coor1, coor2):
        self.coor1 = coor1
        self.coor2 = coor2

    def distance(self):
        dist = math.sqrt( (self.coor2[0] - self.coor1[0])**2 + (self.coor2[1] - self.coor1[1])**2 )
        print(dist)

    def slope(self):
        slope = (self.coor2[1] - self.coor1[1]) / (self.coor2[0] - self.coor1[0])
        print(slope)


coordinate1 = (3,2)
coordinate2 = (8,10)

li = Line(coordinate1, coordinate2)

li.distance()

li.slope()


class Cylinder():
    def __init__(self, height=1, radius=1):
        self.height = height
        self.radius = radius

    def volume(self):
        volume = math.pi * (self.radius**2) * self.height
        print(volume)

    def surface_area(self):
        surface_area = (2 * math.pi * self.radius * self.height) + (2 * math.pi * (self.radius**2))
        print(surface_area)


cyl = Cylinder(height=2,radius=3)

cyl.volume()

cyl.surface_area()

#Homework Solution: https://github.com/Pierian-Data/Complete-Python-3-Bootcamp/blob/master/05-Object%20Oriented%20Programming/03-Object%20Oriented%20Programming%20Homework%20-%20Solution.ipynb