#
# Defines two classes, Point and Triangle.
#
# An object of class Point is created by passing exactly
# 2 integers as arguments to __init__().
# You can assume that nothing but integers will indeed be
# passed as arguments to __init__(), but not that exactly
# 2 arguments will be provided; when that is not the case,
# a PointError error is raised.
# The point class implements the __str__() and __repr__()
# special methods.
#
# An object of class Triangle is created by passing exactly
# 3 points as keyword only arguments to __init__().
# You can assume that exactly three points will indeed be
# passed as arguments to __init__().
# The three points should not be collinear for the triangle
# to be created; otherwise a TriangleError error is raised.
# A triangle object can be modified by changing one two or three
# points thanks to the method change_point_or_points(),
# all of whose arguments are keyword only:
# def change_point_or_points(self, *, point1=None, point2=None, point3=None)
# At any stage, the object maintains correct values
# for perimeter and area.


from math import sqrt


# INSERT YOUR CODE HERE
class PointError(Exception):
    pass


class Point:
    def __init__(self, *args):
        if len(args) != 2:
            raise PointError('quiz_7.PointError: Need two coordinates, point not created.')
        self.x, self.y = args

    def __str__(self):
        return f'Point of x-coordinate {self.x} and y-coordinate {self.y}'

    def __repr__(self):
        return f'Point({self.x}, {self.y})'


class TriangleError(Exception):
    pass

class Triangle:
    def __init__(self, *, point_1, point_2, point_3):
        area, perimeter = self._calculate(point_1, point_2, point_3)

        if area == 0:
            raise TriangleError('Incorrect input, triangle not created.')

        self.point_1 = point_1
        self.point_2 = point_2
        self.point_3 = point_3
        self.area = area
        self.perimeter = perimeter

    def _calculate(self, p1, p2, p3):
        cross = (
            (p2.x - p1.x) * (p3.y - p1.y)
            - (p3.x - p1.x) * (p2.y - p1.y)
        )

        area = abs(cross) / 2

        a = sqrt((p2.x - p1.x)**2 + (p2.y - p1.y)**2)
        b = sqrt((p3.x - p2.x)**2 + (p3.y - p2.y)**2)
        c = sqrt((p1.x - p3.x)**2 + (p1.y - p3.y)**2)

        perimeter = a + b + c

        return area, perimeter

    def change_point_or_points(
        self, *, point_1=None, point_2=None, point_3=None
    ):
        p1 = self.point_1 if point_1 is None else point_1
        p2 = self.point_2 if point_2 is None else point_2
        p3 = self.point_3 if point_3 is None else point_3

        area, perimeter = self._calculate(p1, p2, p3)

        if area == 0:
            print('Incorrect input, triangle not modified.')
            return

        self.point_1 = p1
        self.point_2 = p2
        self.point_3 = p3
        self.area = area
        self.perimeter = perimeter
