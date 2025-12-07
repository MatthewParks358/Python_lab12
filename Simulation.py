from vector2 import Vector2
from sun import Sun
from planet import Planet
from time import sleep
from Constants import simspeed
import turtle
true = True
false = False

class Simulation:
    the_sun = Sun()
    planets = []
    tick = 0

    def __init__(self):
        screen = turtle.Screen()
        screen.colormode(255)
        screen.bgcolor(0, 0, 0)
        screen.setup(width=750, height=750)
        screen.delay(0)

    def set_sun(self, sun):
        self.the_sun = sun

    def add_planet(self, planet):
        self.planets.append(planet)

    def move_planets(self):
        for i in range(len(self.planets)):
            self.planets[i].move()

    # Planets can attract other planets, I thought this would make the simulation more interesting.
    def accel_planets(self):
        for i in range(len(self.planets)):
            self.planets[i].accel(the_sun.mass, the_sun.position)
            for j in range(len(self.planets)):
                if i == j:
                    continue
                self.planets[i].accel(self.planets[j].mass, self.planets[j].position)

    def draw(self):
        #self.the_sun.draw()
        for i in range(len(self.planets)):
            self.planets[i].draw(self.tick)

    def run(self):
        self.tick += 1
        self.move_planets()
        self.accel_planets()
        self.draw()
        # sleep(simspeed)

sim = Simulation()

the_sun = Sun("Proxima Centauri", Vector2(0, 0), 40, 100, 2992)
sim.set_sun(the_sun)

# This set of orbital parameters results in proxima_d swapping orbits with proxima_b before proxima_c throws d in an
# eccentric retrograde orbit, then an instability caused by the limited step size of the simulation causes d to get flung out on a hyperbolic trajectory.
proxima_b = Planet(the_sun, "Proxima b", (230, 200, 170), Vector2(160, 0), 8, 1.05)
proxima_c = Planet(the_sun, "Proxima c", (215, 224, 255), Vector2(300, 0), 20, 7.0)
proxima_d = Planet(the_sun, "Proxima d", (255, 215, 185), Vector2(80, 0), 4, 0.26)

sim.add_planet(proxima_b)
sim.add_planet(proxima_c)
sim.add_planet(proxima_d)

sim.the_sun.draw()

while true:
    sim.run()