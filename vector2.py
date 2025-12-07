true = True
false = False
import math
from copy import deepcopy

class Vector2:
    """
    Stores and computes 2D vectors.
    """
    x = 0.0
    y = 0.0

    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __eq__(self, rhs):
        if not isinstance(rhs, Vector2):
            return false
        return self.x == rhs.x and self.y == rhs.y

    def __add__(self, rhs):
        if not isinstance(rhs, Vector2):
            return false
        temp = deepcopy(self)
        temp.x += rhs.x
        temp.y += rhs.y
        return temp

    def __sub__(self, rhs):
        if not isinstance(rhs, Vector2):
            return false
        temp = deepcopy(self)
        temp.x -= rhs.x
        temp.y -= rhs.y
        return temp

    def __mul__(self, rhs):
        temp = deepcopy(self)
        if isinstance(rhs, Vector2):
            temp.x *= rhs.x
            temp.y *= rhs.y
        if isinstance(rhs, float) or isinstance(rhs, int):
            temp.x *= rhs
            temp.y *= rhs
        return temp

    # Side note: I found it confusing that this method overload isn't called "div"
    def __truediv__(self, rhs):
        temp = deepcopy(self)
        if isinstance(rhs, Vector2):
            temp.x /= rhs.x
            temp.y /= rhs.y
        if isinstance(rhs, float) or isinstance(rhs, int):
            temp.x /= rhs
            temp.y /= rhs
        return temp

    def mag(self):
        """
        :return: The magnitude of the vector.
        """
        return math.sqrt(self.x**2 + self.y**2)

    def normalize(self):
        """
        :return: The vector with a magnitude of one.
        """
        return self / self.mag()

    # Probably don't need this one for the simulation, but I'm including it here for completeness sake.
    def dot(self):
        """
        :return: The dot product of the vector.
        """
        return (self.x * self.x) + (self.y * self.y)

    def tangent(self):
        """
        :return: the vector rotated 90 degrees
        """
        return Vector2(self.y, -self.x)

    def flip(self):
        """
        :return: the vector rotated 180 degrees
        """
        return Vector2(-self.x, -self.y)