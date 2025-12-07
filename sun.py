from vector2 import Vector2
import math
import turtle
true = True
false = False

def clamp(v, minv, maxv):
    if v > maxv:
        return maxv
    if v < minv:
        return minv
    return v

#Python port of the algorithm from this article: https://tannerhelland.com/2012/09/18/convert-temperature-rgb-algorithm-code.html#SnippetTab
def color_from_temperature(kelvin):
    k = clamp(kelvin, 800.0, 40000.0)/100.0
    red = 0.0
    green = 0.0
    blue = 0.0

    #Red Calc
    if k <= 66:
        red = 255
    else:
        red = clamp( 329.698727446 * ( k - 60 ) ** -0.1332047592, 0.0, 255.0 )

    #Green Calc
    if k <= 66:
        green = clamp( 99.4708025861*math.log( k ) - 161.1195681661, 0.0, 255.0 )
    else:
        green = clamp( 288.1221695283 * ( k-60 ) ** -0.0755148492, 0.0, 255.0 )

    #Blue Calc
    if k >= 66:
        blue = 255
    else:
        if k <= 19:
            blue = 0
        else:
            blue = clamp( 138.5177312231*math.log( k-10 ) - 305.0447927307, 0.0, 255.0 )

    return int(red), int(green), int(blue)

class Sun:
    name = ""
    position = Vector2(0, 0)
    radius = 1.0
    mass = 1.0
    temperature = 1.0
    t = turtle.Turtle()

    def get_pos(self):
        return self.position
    def get_mass(self):
        return self.mass

    def set_pos(self, pos):
        if not isinstance(pos, Vector2):
            return
        self.position = pos
    def set_mass(self, mass):
        self.mass = mass

    def __init__(self, name="", position=Vector2(0.0,0.0), radius=1.0, mass=1.0, temperature=1.0):
        self.name = name
        self.position = position
        self.radius = radius
        self.mass = mass
        self.temperature = temperature
        self.t.speed(0)
        self.t.hideturtle()

    def __str__(self):
        return f"{self.name}, temp = {self.temperature}K, radius = {self.radius}\npos = (x{self.position.x}, y{self.position.y})"

    def draw(self):
        if not isinstance(self.t, turtle.Turtle):
            return
        self.t.clear()
        self.t.fillcolor(color_from_temperature(self.temperature))
        self.t.penup()
        self.t.goto(self.position.x, self.position.y + self.radius)
        self.t.pendown()
        self.t.begin_fill()
        for i in range(16):
            angle = (i/16)*(2*math.pi)+(math.pi/2)
            offset = Vector2(math.cos(angle), math.sin(angle)) * self.radius
            actual_pos = offset + self.position
            self.t.goto(actual_pos.x, actual_pos.y)
        self.t.end_fill()