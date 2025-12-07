from vector2 import Vector2
from Constants import g
from Constants import simspeed
import math
import turtle
true = True
false = False

def get_orbit_vel(center_force, planet_pos_sun_relative):
    speed = math.sqrt(center_force / planet_pos_sun_relative.mag())
    direction = planet_pos_sun_relative.tangent().normalize()
    return direction * speed

class Planet:
    name = ""
    color = (255,255,255)
    position = Vector2(0, 0)
    velocity = Vector2(0, 0)
    radius = 1.0
    mass = 1.0
    t = turtle.Turtle()

    #Gets
    def get_pos(self):
        return self.position
    def get_vel(self):
        return self.velocity
    def get_mass(self):
        return self.mass

    #Sets
    def set_pos(self, pos):
        if not isinstance(pos, Vector2):
            return
        self.position = pos
    def set_vel(self, vel):
        if not isinstance(vel, Vector2):
            return
        self.velocity = vel
    def set_mass(self, mass):
        self.mass = mass

    #Physics
    def move(self):
        self.position += self.velocity * simspeed

    def accel(self, other_mass, other_pos):
        direction = (other_pos - self.position)
        if direction.x == 0.0 and direction.y == 0.0:
            direction.x = 1.0
        force = g*(self.mass * other_mass / direction.mag()**2)
        acceleration = direction.normalize() * force / self.mass
        self.velocity += acceleration * simspeed

    #Other
    def __init__(self, sun, name="", color=(255,255,255), position=Vector2(0.0,0.0), radius=1.0, mass=1.0):
        self.name = name
        self.color = color
        self.position = position
        self.velocity = get_orbit_vel(sun.mass*g, position-sun.position)
        self.radius = radius
        self.mass = mass
        self.t.speed(0)
        self.t.hideturtle()

    def __str__(self):
        return f"{self.name}, radius = {self.radius}\npos = (x{self.position.x}, y{self.position.y}\nvel = (x{self.velocity.x}, y{self.velocity.y})"

    def draw(self, tick):
        if not isinstance(self.t, turtle.Turtle):
            return
        if tick % 6 == 0:
            self.t.clear()
        self.t.fillcolor(self.color)
        self.t.penup()
        self.t.goto(self.position.x, self.position.y + self.radius)
        self.t.pendown()
        self.t.begin_fill()
        for i in range(12):
            angle = (i/12)*(2*math.pi)+(math.pi/2)
            offset = Vector2(math.cos(angle), math.sin(angle)) * self.radius
            actual_pos = offset + self.position
            self.t.goto(actual_pos.x, actual_pos.y)
        self.t.end_fill()

    def dist_from_sun(self, sun_pos):
        return (sun_pos - self.position).mag()

    def is_on_escape_trajectory(self, other_mass, other_pos):
        dist = (other_pos - self.position).mag()
        escape_vel = math.sqrt(2*g*other_mass/dist)
        return self.velocity.mag() >= escape_vel